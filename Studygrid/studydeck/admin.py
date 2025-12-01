from django.contrib import admin
from .models import CustomUser, Note, Comment, Report

class NoteInline(admin.TabularInline):
    model = Note
    extra = 0
    readonly_fields = ('title', 'subject', 'department', 'uploaded_at')
    can_delete = True  # inline la direct delete panna mudiyum

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'total_uploads', 'total_views')
    search_fields = ('username', 'email')
    inlines = [NoteInline]

    # custom admin action: delete selected users + their notes
    actions = ['delete_users_and_notes']

    def delete_users_and_notes(self, request, queryset):
        """
        Admin action: delete selected users and all their notes/comments/reports.
        """
        for user in queryset:
            # related Notes, Comments, Reports are CASCADE; just delete user
            user.delete()
        self.message_user(request, "Selected users and their notes were deleted.")
    delete_users_and_notes.short_description = "Delete selected users and ALL their notes"

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'department', 'author', 'uploaded_at')
    search_fields = ('title', 'subject', 'department', 'tags', 'author__username')
    list_filter = ('subject', 'department')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('note', 'author', 'created_at')
    search_fields = ('note__title', 'author__username', 'text')

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('note', 'reporter', 'created_at')
    search_fields = ('note__title', 'reporter__username', 'reason')
