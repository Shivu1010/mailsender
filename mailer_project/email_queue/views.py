from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .models import MessageTemplate, Recipient, EmailQueue, UploadSession
from .forms import MessageTemplateForm, ExcelUploadForm
from .tasks import send_email_task
import openpyxl
import re

def replace_template_placeholders(template_body, name):
    """Replace {{name}} with actual name in template"""
    return template_body.replace('{{name}}', name)

@login_required(login_url='auth_system:login')
@require_http_methods(["GET", "POST"])
def dashboard(request):
    """Main dashboard for logged-in users"""
    user = request.user
    recipients = Recipient.objects.filter(user=user)
    templates = MessageTemplate.objects.filter(user=user)
    email_queue = EmailQueue.objects.filter(user=user)

    stats = {
        'total_recipients': recipients.count(),
        'total_templates': templates.count(),
        'pending_emails': email_queue.filter(status='pending').count(),
        'sent_emails': email_queue.filter(status='sent').count(),
        'failed_emails': email_queue.filter(status='failed').count(),
    }

    return render(request, 'email_queue/dashboard.html', {
        'recipients': recipients,
        'templates': templates,
        'email_queue': email_queue,
        'stats': stats,
    })

@login_required(login_url='auth_system:login')
@require_http_methods(["GET", "POST"])
def upload_excel(request):
    """Handle Excel file upload"""
    user = request.user
    
    if request.method == 'POST':
        form = ExcelUploadForm(request.POST, request.FILES)
        if form.is_valid():
            upload_session = form.save(commit=False)
            upload_session.user = user
            upload_session.save()
            
            try:
                # Parse Excel file
                excel_file = upload_session.file.open('rb')
                workbook = openpyxl.load_workbook(excel_file)
                sheet = workbook.active
                
                recipient_count = 0
                # Get headers
                headers = {}
                for col_idx, cell in enumerate(sheet[1]):
                    if cell.value:
                        headers[cell.value.lower().strip()] = col_idx
                
                # Validate headers
                if 'name' not in headers or 'email' not in headers:
                    messages.error(request, 'Excel file must have "name" and "email" columns.')
                    return redirect('email_queue:upload_excel')
                
                # Read and store recipients
                for row_idx in range(2, sheet.max_row + 1):
                    name_cell = sheet.cell(row=row_idx, column=headers['name'] + 1).value
                    email_cell = sheet.cell(row=row_idx, column=headers['email'] + 1).value
                    
                    if name_cell and email_cell:
                        # Validate email format
                        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
                        if not re.match(email_pattern, str(email_cell).strip()):
                            messages.warning(request, f'Invalid email format: {email_cell}')
                            continue
                        
                        # Create or update recipient
                        recipient, created = Recipient.objects.get_or_create(
                            user=user,
                            email=str(email_cell).strip(),
                            defaults={'name': str(name_cell).strip()}
                        )
                        if created:
                            recipient_count += 1
                
                upload_session.recipient_count = recipient_count
                upload_session.save()
                
                messages.success(request, f'Successfully uploaded {recipient_count} recipients!')
                return redirect('email_queue:email_queue_view')
            
            except Exception as e:
                messages.error(request, f'Error processing Excel file: {str(e)}')
                upload_session.delete()
                return redirect('email_queue:upload_excel')
    else:
        form = ExcelUploadForm()
    
    return render(request, 'email_queue/upload_excel.html', {'form': form})

@login_required(login_url='auth_system:login')
@require_http_methods(["GET"])
def email_queue_view(request):
    """Display email queue"""
    user = request.user
    email_queue = EmailQueue.objects.filter(user=user).select_related('recipient', 'template')
    
    # Paginate if needed
    page_number = request.GET.get('page', 1)
    items_per_page = 20
    
    start_idx = (int(page_number) - 1) * items_per_page
    end_idx = start_idx + items_per_page
    
    total_items = email_queue.count()
    total_pages = (total_items + items_per_page - 1) // items_per_page
    
    email_queue_page = email_queue[start_idx:end_idx]
    
    return render(request, 'email_queue/email_queue.html', {
        'email_queue': email_queue_page,
        'total_items': total_items,
        'current_page': int(page_number),
        'total_pages': total_pages,
    })

@login_required(login_url='auth_system:login')
@require_http_methods(["GET", "POST"])
def create_template(request):
    """Create or update message template"""
    user = request.user
    
    if request.method == 'POST':
        form = MessageTemplateForm(request.POST)
        if form.is_valid():
            template = form.save(commit=False)
            template.user = user
            template.save()
            messages.success(request, 'Template created successfully!')
            return redirect('email_queue:compose_email')
    else:
        form = MessageTemplateForm()
    
    return render(request, 'email_queue/create_template.html', {'form': form})

@login_required(login_url='auth_system:login')
@require_http_methods(["GET", "POST"])
def compose_email(request):
    """Compose and send emails"""
    user = request.user
    recipients = Recipient.objects.filter(user=user)
    templates = MessageTemplate.objects.filter(user=user)
    
    if request.method == 'POST':
        template_id = request.POST.get('template_id')
        
        if not template_id:
            messages.error(request, 'Please select a template.')
            return redirect('email_queue:compose_email')
        
        try:
            template = MessageTemplate.objects.get(id=template_id, user=user)
        except MessageTemplate.DoesNotExist:
            messages.error(request, 'Template not found.')
            return redirect('email_queue:compose_email')
        
        # Create email queue entries for all recipients
        email_count = 0
        for recipient in recipients:
            # Replace placeholders
            personalized_body = replace_template_placeholders(template.body, recipient.name)
            personalized_subject = replace_template_placeholders(template.subject, recipient.name)
            
            # Create email queue entry
            email_obj = EmailQueue.objects.create(
                user=user,
                recipient=recipient,
                template=template,
                subject=personalized_subject,
                body=personalized_body,
                status='pending'
            )
            email_count += 1
        
        messages.success(request, f'Created {email_count} emails in queue!')
        return redirect('email_queue:email_queue_view')
    
    return render(request, 'email_queue/compose_email.html', {
        'recipients': recipients,
        'templates': templates,
    })

@login_required(login_url='auth_system:login')
@require_http_methods(["POST"])
def send_all_emails(request):
    """Send all pending emails"""
    user = request.user
    pending_emails = EmailQueue.objects.filter(user=user, status='pending')
    
    email_count = 0
    for email_obj in pending_emails:
        # Queue the task
        send_email_task.delay(email_obj.id)
        email_count += 1
    
    messages.success(request, f'Queued {email_count} emails for sending!')
    return redirect('email_queue:email_queue_view')

@login_required(login_url='auth_system:login')
@require_http_methods(["POST"])
def delete_recipient(request, recipient_id):
    """Delete a recipient"""
    user = request.user
    recipient = get_object_or_404(Recipient, id=recipient_id, user=user)
    recipient.delete()
    messages.success(request, f'Recipient {recipient.email} deleted.')
    return redirect('email_queue:dashboard')

@login_required(login_url='auth_system:login')
@require_http_methods(["GET"])
def recipient_list(request):
    """View all recipients"""
    user = request.user
    recipients = Recipient.objects.filter(user=user)
    
    return render(request, 'email_queue/recipient_list.html', {
        'recipients': recipients,
    })
