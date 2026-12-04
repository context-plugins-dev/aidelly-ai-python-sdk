from .action_approval_batch_error import ActionApprovalBatchErrorBody, action_approval_batch_error_mapper
from .action_approval_items_error import ActionApprovalItemsErrorBody, action_approval_items_error_mapper
from .add_brain_document_error import AddBrainDocumentErrorBody, add_brain_document_error_mapper
from .add_brain_entry_error import AddBrainEntryErrorBody, add_brain_entry_error_mapper
from .add_competitor_error import AddCompetitorErrorBody, add_competitor_error_mapper
from .add_creator_error import AddCreatorErrorBody, add_creator_error_mapper
from .add_queue_items_error import AddQueueItemsErrorBody, add_queue_items_error_mapper
from .archive_brain_entry_error import ArchiveBrainEntryErrorBody, archive_brain_entry_error_mapper
from .bulk_create_posts_error import BulkCreatePostsErrorBody, bulk_create_posts_error_mapper
from .cancel_post_error import CancelPostErrorBody, cancel_post_error_mapper
from .cancel_scheduled_post_error import CancelScheduledPostErrorBody, cancel_scheduled_post_error_mapper
from .complete_brain_document_upload_error import (
    CompleteBrainDocumentUploadErrorBody,
    complete_brain_document_upload_error_mapper,
)
from .connect_ecommerce_store_error import ConnectEcommerceStoreErrorBody, connect_ecommerce_store_error_mapper
from .create_brain_document_upload_url_error import (
    CreateBrainDocumentUploadUrlErrorBody,
    create_brain_document_upload_url_error_mapper,
)
from .create_bulk_fill_job_error import CreateBulkFillJobErrorBody, create_bulk_fill_job_error_mapper
from .create_client_review_link_error import CreateClientReviewLinkErrorBody, create_client_review_link_error_mapper
from .create_connect_link_error import CreateConnectLinkErrorBody, create_connect_link_error_mapper
from .create_content_automation_error import CreateContentAutomationErrorBody, create_content_automation_error_mapper
from .create_destination_preset_error import CreateDestinationPresetErrorBody, create_destination_preset_error_mapper
from .create_draft_error import CreateDraftErrorBody, create_draft_error_mapper
from .create_idea_error import CreateIdeaErrorBody, create_idea_error_mapper
from .create_inbox_automation_error import CreateInboxAutomationErrorBody, create_inbox_automation_error_mapper
from .create_media_upload_url_error import CreateMediaUploadUrlErrorBody, create_media_upload_url_error_mapper
from .create_photo_error import CreatePhotoErrorBody, create_photo_error_mapper
from .create_post_comment_error import CreatePostCommentErrorBody, create_post_comment_error_mapper
from .create_post_error import CreatePostErrorBody, create_post_error_mapper
from .create_queue_error import CreateQueueErrorBody, create_queue_error_mapper
from .create_report_error import CreateReportErrorBody, create_report_error_mapper
from .create_report_link_error import CreateReportLinkErrorBody, create_report_link_error_mapper
from .create_report_schedule_error import CreateReportScheduleErrorBody, create_report_schedule_error_mapper
from .create_repurpose_job_error import CreateRepurposeJobErrorBody, create_repurpose_job_error_mapper
from .create_scheduled_post_error import CreateScheduledPostErrorBody, create_scheduled_post_error_mapper
from .create_short_link_error import CreateShortLinkErrorBody, create_short_link_error_mapper
from .create_task_error import CreateTaskErrorBody, create_task_error_mapper
from .create_webhook_error import CreateWebhookErrorBody, create_webhook_error_mapper
from .create_workspace_error import CreateWorkspaceErrorBody, create_workspace_error_mapper
from .delete_brain_document_error import DeleteBrainDocumentErrorBody, delete_brain_document_error_mapper
from .delete_calendar_event_error import DeleteCalendarEventErrorBody, delete_calendar_event_error_mapper
from .delete_calendar_share_link_error import DeleteCalendarShareLinkErrorBody, delete_calendar_share_link_error_mapper
from .delete_campaign_error import DeleteCampaignErrorBody, delete_campaign_error_mapper
from .delete_content_automation_error import DeleteContentAutomationErrorBody, delete_content_automation_error_mapper
from .delete_draft_error import DeleteDraftErrorBody, delete_draft_error_mapper
from .delete_inbox_automation_error import DeleteInboxAutomationErrorBody, delete_inbox_automation_error_mapper
from .delete_post_comment_error import DeletePostCommentErrorBody, delete_post_comment_error_mapper
from .delete_report_schedule_error import DeleteReportScheduleErrorBody, delete_report_schedule_error_mapper
from .delete_short_link_error import DeleteShortLinkErrorBody, delete_short_link_error_mapper
from .delete_task_error import DeleteTaskErrorBody, delete_task_error_mapper
from .delete_webhook_error import DeleteWebhookErrorBody, delete_webhook_error_mapper
from .delete_workspace_error import DeleteWorkspaceErrorBody, delete_workspace_error_mapper
from .disconnect_ecommerce_store_error import DisconnectEcommerceStoreErrorBody, disconnect_ecommerce_store_error_mapper
from .draft_inbox_reply_error import DraftInboxReplyErrorBody, draft_inbox_reply_error_mapper
from .get_agency_overview_error import GetAgencyOverviewErrorBody, get_agency_overview_error_mapper
from .get_ai_credit_balance_error import GetAiCreditBalanceErrorBody, get_ai_credit_balance_error_mapper
from .get_analytics_summary_error import GetAnalyticsSummaryErrorBody, get_analytics_summary_error_mapper
from .get_analytics_unified_error import GetAnalyticsUnifiedErrorBody, get_analytics_unified_error_mapper
from .get_approval_error import GetApprovalErrorBody, get_approval_error_mapper
from .get_bio_page_error import GetBioPageErrorBody, get_bio_page_error_mapper
from .get_brain_context_error import GetBrainContextErrorBody, get_brain_context_error_mapper
from .get_brain_document_error import GetBrainDocumentErrorBody, get_brain_document_error_mapper
from .get_brain_entry_error import GetBrainEntryErrorBody, get_brain_entry_error_mapper
from .get_brand_profile_error import GetBrandProfileErrorBody, get_brand_profile_error_mapper
from .get_brand_settings_context_error import GetBrandSettingsContextErrorBody, get_brand_settings_context_error_mapper
from .get_bulk_fill_job_error import GetBulkFillJobErrorBody, get_bulk_fill_job_error_mapper
from .get_content_automation_error import GetContentAutomationErrorBody, get_content_automation_error_mapper
from .get_draft_error import GetDraftErrorBody, get_draft_error_mapper
from .get_ecommerce_store_error import GetEcommerceStoreErrorBody, get_ecommerce_store_error_mapper
from .get_inbox_lead_error import GetInboxLeadErrorBody, get_inbox_lead_error_mapper
from .get_post_analytics_error import GetPostAnalyticsErrorBody, get_post_analytics_error_mapper
from .get_post_error import GetPostErrorBody, get_post_error_mapper
from .get_report_error import GetReportErrorBody, get_report_error_mapper
from .get_report_schedule_error import GetReportScheduleErrorBody, get_report_schedule_error_mapper
from .get_repurpose_job_error import GetRepurposeJobErrorBody, get_repurpose_job_error_mapper
from .get_scheduled_post_error import GetScheduledPostErrorBody, get_scheduled_post_error_mapper
from .get_task_error import GetTaskErrorBody, get_task_error_mapper
from .get_usage_error import GetUsageErrorBody, get_usage_error_mapper
from .get_white_label_config_error import GetWhiteLabelConfigErrorBody, get_white_label_config_error_mapper
from .get_workspace_error import GetWorkspaceErrorBody, get_workspace_error_mapper
from .invite_workspace_member_error import InviteWorkspaceMemberErrorBody, invite_workspace_member_error_mapper
from .list_accounts_error import ListAccountsErrorBody, list_accounts_error_mapper
from .list_activity_error import ListActivityErrorBody, list_activity_error_mapper
from .list_analytics_insights_error import ListAnalyticsInsightsErrorBody, list_analytics_insights_error_mapper
from .list_approvals_error import ListApprovalsErrorBody, list_approvals_error_mapper
from .list_brain_documents_error import ListBrainDocumentsErrorBody, list_brain_documents_error_mapper
from .list_brain_entries_error import ListBrainEntriesErrorBody, list_brain_entries_error_mapper
from .list_calendar_events_error import ListCalendarEventsErrorBody, list_calendar_events_error_mapper
from .list_client_review_links_error import ListClientReviewLinksErrorBody, list_client_review_links_error_mapper
from .list_competitors_error import ListCompetitorsErrorBody, list_competitors_error_mapper
from .list_connect_link_connections_error import (
    ListConnectLinkConnectionsErrorBody,
    list_connect_link_connections_error_mapper,
)
from .list_connect_links_error import ListConnectLinksErrorBody, list_connect_links_error_mapper
from .list_connection_attempts_error import ListConnectionAttemptsErrorBody, list_connection_attempts_error_mapper
from .list_content_automations_error import ListContentAutomationsErrorBody, list_content_automations_error_mapper
from .list_creators_error import ListCreatorsErrorBody, list_creators_error_mapper
from .list_destination_presets_error import ListDestinationPresetsErrorBody, list_destination_presets_error_mapper
from .list_drafts_error import ListDraftsErrorBody, list_drafts_error_mapper
from .list_ecommerce_stores_error import ListEcommerceStoresErrorBody, list_ecommerce_stores_error_mapper
from .list_ideas_error import ListIdeasErrorBody, list_ideas_error_mapper
from .list_image_editor_outputs_error import ListImageEditorOutputsErrorBody, list_image_editor_outputs_error_mapper
from .list_inbox_automations_error import ListInboxAutomationsErrorBody, list_inbox_automations_error_mapper
from .list_inbox_items_error import ListInboxItemsErrorBody, list_inbox_items_error_mapper
from .list_inbox_leads_error import ListInboxLeadsErrorBody, list_inbox_leads_error_mapper
from .list_pinterest_boards_error import ListPinterestBoardsErrorBody, list_pinterest_boards_error_mapper
from .list_post_comments_error import ListPostCommentsErrorBody, list_post_comments_error_mapper
from .list_posts_error import ListPostsErrorBody, list_posts_error_mapper
from .list_prompts_error import ListPromptsErrorBody, list_prompts_error_mapper
from .list_queues_error import ListQueuesErrorBody, list_queues_error_mapper
from .list_report_links_error import ListReportLinksErrorBody, list_report_links_error_mapper
from .list_report_schedules_error import ListReportSchedulesErrorBody, list_report_schedules_error_mapper
from .list_reports_error import ListReportsErrorBody, list_reports_error_mapper
from .list_repurpose_jobs_error import ListRepurposeJobsErrorBody, list_repurpose_jobs_error_mapper
from .list_short_links_error import ListShortLinksErrorBody, list_short_links_error_mapper
from .list_social_connections_error import ListSocialConnectionsErrorBody, list_social_connections_error_mapper
from .list_tasks_error import ListTasksErrorBody, list_tasks_error_mapper
from .list_viral_trends_error import ListViralTrendsErrorBody, list_viral_trends_error_mapper
from .list_webhook_deliveries_error import ListWebhookDeliveriesErrorBody, list_webhook_deliveries_error_mapper
from .list_webhooks_error import ListWebhooksErrorBody, list_webhooks_error_mapper
from .list_workspace_members_error import ListWorkspaceMembersErrorBody, list_workspace_members_error_mapper
from .list_workspaces_error import ListWorkspacesErrorBody, list_workspaces_error_mapper
from .preview_destination_preset_error import PreviewDestinationPresetErrorBody, preview_destination_preset_error_mapper
from .regenerate_analytics_insights_error import (
    RegenerateAnalyticsInsightsErrorBody,
    regenerate_analytics_insights_error_mapper,
)
from .remove_workspace_member_error import RemoveWorkspaceMemberErrorBody, remove_workspace_member_error_mapper
from .respond_inbox_item_error import RespondInboxItemErrorBody, respond_inbox_item_error_mapper
from .revoke_client_review_link_error import RevokeClientReviewLinkErrorBody, revoke_client_review_link_error_mapper
from .revoke_connect_link_error import RevokeConnectLinkErrorBody, revoke_connect_link_error_mapper
from .revoke_report_link_error import RevokeReportLinkErrorBody, revoke_report_link_error_mapper
from .revoke_workspace_invitation_error import (
    RevokeWorkspaceInvitationErrorBody,
    revoke_workspace_invitation_error_mapper,
)
from .run_prompt_error import RunPromptErrorBody, run_prompt_error_mapper
from .search_brain_error import SearchBrainErrorBody, search_brain_error_mapper
from .trigger_content_automation_error import TriggerContentAutomationErrorBody, trigger_content_automation_error_mapper
from .update_analytics_insight_error import UpdateAnalyticsInsightErrorBody, update_analytics_insight_error_mapper
from .update_brain_entry_error import UpdateBrainEntryErrorBody, update_brain_entry_error_mapper
from .update_brand_profile_error import UpdateBrandProfileErrorBody, update_brand_profile_error_mapper
from .update_calendar_event_error import UpdateCalendarEventErrorBody, update_calendar_event_error_mapper
from .update_connect_link_error import UpdateConnectLinkErrorBody, update_connect_link_error_mapper
from .update_content_automation_error import UpdateContentAutomationErrorBody, update_content_automation_error_mapper
from .update_draft_error import UpdateDraftErrorBody, update_draft_error_mapper
from .update_inbox_automation_error import UpdateInboxAutomationErrorBody, update_inbox_automation_error_mapper
from .update_post_comment_error import UpdatePostCommentErrorBody, update_post_comment_error_mapper
from .update_post_error import UpdatePostErrorBody, update_post_error_mapper
from .update_report_schedule_error import UpdateReportScheduleErrorBody, update_report_schedule_error_mapper
from .update_task_error import UpdateTaskErrorBody, update_task_error_mapper
from .update_white_label_config_error import UpdateWhiteLabelConfigErrorBody, update_white_label_config_error_mapper
from .update_workspace_error import UpdateWorkspaceErrorBody, update_workspace_error_mapper
from .update_workspace_member_error import UpdateWorkspaceMemberErrorBody, update_workspace_member_error_mapper
from .upload_media_error import UploadMediaErrorBody, upload_media_error_mapper

__all__ = [
    "ActionApprovalBatchErrorBody",
    "ActionApprovalItemsErrorBody",
    "AddBrainDocumentErrorBody",
    "AddBrainEntryErrorBody",
    "AddCompetitorErrorBody",
    "AddCreatorErrorBody",
    "AddQueueItemsErrorBody",
    "ArchiveBrainEntryErrorBody",
    "BulkCreatePostsErrorBody",
    "CancelPostErrorBody",
    "CancelScheduledPostErrorBody",
    "CompleteBrainDocumentUploadErrorBody",
    "ConnectEcommerceStoreErrorBody",
    "CreateBrainDocumentUploadUrlErrorBody",
    "CreateBulkFillJobErrorBody",
    "CreateClientReviewLinkErrorBody",
    "CreateConnectLinkErrorBody",
    "CreateContentAutomationErrorBody",
    "CreateDestinationPresetErrorBody",
    "CreateDraftErrorBody",
    "CreateIdeaErrorBody",
    "CreateInboxAutomationErrorBody",
    "CreateMediaUploadUrlErrorBody",
    "CreatePhotoErrorBody",
    "CreatePostCommentErrorBody",
    "CreatePostErrorBody",
    "CreateQueueErrorBody",
    "CreateReportErrorBody",
    "CreateReportLinkErrorBody",
    "CreateReportScheduleErrorBody",
    "CreateRepurposeJobErrorBody",
    "CreateScheduledPostErrorBody",
    "CreateShortLinkErrorBody",
    "CreateTaskErrorBody",
    "CreateWebhookErrorBody",
    "CreateWorkspaceErrorBody",
    "DeleteBrainDocumentErrorBody",
    "DeleteCalendarEventErrorBody",
    "DeleteCalendarShareLinkErrorBody",
    "DeleteCampaignErrorBody",
    "DeleteContentAutomationErrorBody",
    "DeleteDraftErrorBody",
    "DeleteInboxAutomationErrorBody",
    "DeletePostCommentErrorBody",
    "DeleteReportScheduleErrorBody",
    "DeleteShortLinkErrorBody",
    "DeleteTaskErrorBody",
    "DeleteWebhookErrorBody",
    "DeleteWorkspaceErrorBody",
    "DisconnectEcommerceStoreErrorBody",
    "DraftInboxReplyErrorBody",
    "GetAgencyOverviewErrorBody",
    "GetAiCreditBalanceErrorBody",
    "GetAnalyticsSummaryErrorBody",
    "GetAnalyticsUnifiedErrorBody",
    "GetApprovalErrorBody",
    "GetBioPageErrorBody",
    "GetBrainContextErrorBody",
    "GetBrainDocumentErrorBody",
    "GetBrainEntryErrorBody",
    "GetBrandProfileErrorBody",
    "GetBrandSettingsContextErrorBody",
    "GetBulkFillJobErrorBody",
    "GetContentAutomationErrorBody",
    "GetDraftErrorBody",
    "GetEcommerceStoreErrorBody",
    "GetInboxLeadErrorBody",
    "GetPostAnalyticsErrorBody",
    "GetPostErrorBody",
    "GetReportErrorBody",
    "GetReportScheduleErrorBody",
    "GetRepurposeJobErrorBody",
    "GetScheduledPostErrorBody",
    "GetTaskErrorBody",
    "GetUsageErrorBody",
    "GetWhiteLabelConfigErrorBody",
    "GetWorkspaceErrorBody",
    "InviteWorkspaceMemberErrorBody",
    "ListAccountsErrorBody",
    "ListActivityErrorBody",
    "ListAnalyticsInsightsErrorBody",
    "ListApprovalsErrorBody",
    "ListBrainDocumentsErrorBody",
    "ListBrainEntriesErrorBody",
    "ListCalendarEventsErrorBody",
    "ListClientReviewLinksErrorBody",
    "ListCompetitorsErrorBody",
    "ListConnectLinkConnectionsErrorBody",
    "ListConnectLinksErrorBody",
    "ListConnectionAttemptsErrorBody",
    "ListContentAutomationsErrorBody",
    "ListCreatorsErrorBody",
    "ListDestinationPresetsErrorBody",
    "ListDraftsErrorBody",
    "ListEcommerceStoresErrorBody",
    "ListIdeasErrorBody",
    "ListImageEditorOutputsErrorBody",
    "ListInboxAutomationsErrorBody",
    "ListInboxItemsErrorBody",
    "ListInboxLeadsErrorBody",
    "ListPinterestBoardsErrorBody",
    "ListPostCommentsErrorBody",
    "ListPostsErrorBody",
    "ListPromptsErrorBody",
    "ListQueuesErrorBody",
    "ListReportLinksErrorBody",
    "ListReportSchedulesErrorBody",
    "ListReportsErrorBody",
    "ListRepurposeJobsErrorBody",
    "ListShortLinksErrorBody",
    "ListSocialConnectionsErrorBody",
    "ListTasksErrorBody",
    "ListViralTrendsErrorBody",
    "ListWebhookDeliveriesErrorBody",
    "ListWebhooksErrorBody",
    "ListWorkspaceMembersErrorBody",
    "ListWorkspacesErrorBody",
    "PreviewDestinationPresetErrorBody",
    "RegenerateAnalyticsInsightsErrorBody",
    "RemoveWorkspaceMemberErrorBody",
    "RespondInboxItemErrorBody",
    "RevokeClientReviewLinkErrorBody",
    "RevokeConnectLinkErrorBody",
    "RevokeReportLinkErrorBody",
    "RevokeWorkspaceInvitationErrorBody",
    "RunPromptErrorBody",
    "SearchBrainErrorBody",
    "TriggerContentAutomationErrorBody",
    "UpdateAnalyticsInsightErrorBody",
    "UpdateBrainEntryErrorBody",
    "UpdateBrandProfileErrorBody",
    "UpdateCalendarEventErrorBody",
    "UpdateConnectLinkErrorBody",
    "UpdateContentAutomationErrorBody",
    "UpdateDraftErrorBody",
    "UpdateInboxAutomationErrorBody",
    "UpdatePostCommentErrorBody",
    "UpdatePostErrorBody",
    "UpdateReportScheduleErrorBody",
    "UpdateTaskErrorBody",
    "UpdateWhiteLabelConfigErrorBody",
    "UpdateWorkspaceErrorBody",
    "UpdateWorkspaceMemberErrorBody",
    "UploadMediaErrorBody",
    "action_approval_batch_error_mapper",
    "action_approval_items_error_mapper",
    "add_brain_document_error_mapper",
    "add_brain_entry_error_mapper",
    "add_competitor_error_mapper",
    "add_creator_error_mapper",
    "add_queue_items_error_mapper",
    "archive_brain_entry_error_mapper",
    "bulk_create_posts_error_mapper",
    "cancel_post_error_mapper",
    "cancel_scheduled_post_error_mapper",
    "complete_brain_document_upload_error_mapper",
    "connect_ecommerce_store_error_mapper",
    "create_brain_document_upload_url_error_mapper",
    "create_bulk_fill_job_error_mapper",
    "create_client_review_link_error_mapper",
    "create_connect_link_error_mapper",
    "create_content_automation_error_mapper",
    "create_destination_preset_error_mapper",
    "create_draft_error_mapper",
    "create_idea_error_mapper",
    "create_inbox_automation_error_mapper",
    "create_media_upload_url_error_mapper",
    "create_photo_error_mapper",
    "create_post_comment_error_mapper",
    "create_post_error_mapper",
    "create_queue_error_mapper",
    "create_report_error_mapper",
    "create_report_link_error_mapper",
    "create_report_schedule_error_mapper",
    "create_repurpose_job_error_mapper",
    "create_scheduled_post_error_mapper",
    "create_short_link_error_mapper",
    "create_task_error_mapper",
    "create_webhook_error_mapper",
    "create_workspace_error_mapper",
    "delete_brain_document_error_mapper",
    "delete_calendar_event_error_mapper",
    "delete_calendar_share_link_error_mapper",
    "delete_campaign_error_mapper",
    "delete_content_automation_error_mapper",
    "delete_draft_error_mapper",
    "delete_inbox_automation_error_mapper",
    "delete_post_comment_error_mapper",
    "delete_report_schedule_error_mapper",
    "delete_short_link_error_mapper",
    "delete_task_error_mapper",
    "delete_webhook_error_mapper",
    "delete_workspace_error_mapper",
    "disconnect_ecommerce_store_error_mapper",
    "draft_inbox_reply_error_mapper",
    "get_agency_overview_error_mapper",
    "get_ai_credit_balance_error_mapper",
    "get_analytics_summary_error_mapper",
    "get_analytics_unified_error_mapper",
    "get_approval_error_mapper",
    "get_bio_page_error_mapper",
    "get_brain_context_error_mapper",
    "get_brain_document_error_mapper",
    "get_brain_entry_error_mapper",
    "get_brand_profile_error_mapper",
    "get_brand_settings_context_error_mapper",
    "get_bulk_fill_job_error_mapper",
    "get_content_automation_error_mapper",
    "get_draft_error_mapper",
    "get_ecommerce_store_error_mapper",
    "get_inbox_lead_error_mapper",
    "get_post_analytics_error_mapper",
    "get_post_error_mapper",
    "get_report_error_mapper",
    "get_report_schedule_error_mapper",
    "get_repurpose_job_error_mapper",
    "get_scheduled_post_error_mapper",
    "get_task_error_mapper",
    "get_usage_error_mapper",
    "get_white_label_config_error_mapper",
    "get_workspace_error_mapper",
    "invite_workspace_member_error_mapper",
    "list_accounts_error_mapper",
    "list_activity_error_mapper",
    "list_analytics_insights_error_mapper",
    "list_approvals_error_mapper",
    "list_brain_documents_error_mapper",
    "list_brain_entries_error_mapper",
    "list_calendar_events_error_mapper",
    "list_client_review_links_error_mapper",
    "list_competitors_error_mapper",
    "list_connect_link_connections_error_mapper",
    "list_connect_links_error_mapper",
    "list_connection_attempts_error_mapper",
    "list_content_automations_error_mapper",
    "list_creators_error_mapper",
    "list_destination_presets_error_mapper",
    "list_drafts_error_mapper",
    "list_ecommerce_stores_error_mapper",
    "list_ideas_error_mapper",
    "list_image_editor_outputs_error_mapper",
    "list_inbox_automations_error_mapper",
    "list_inbox_items_error_mapper",
    "list_inbox_leads_error_mapper",
    "list_pinterest_boards_error_mapper",
    "list_post_comments_error_mapper",
    "list_posts_error_mapper",
    "list_prompts_error_mapper",
    "list_queues_error_mapper",
    "list_report_links_error_mapper",
    "list_report_schedules_error_mapper",
    "list_reports_error_mapper",
    "list_repurpose_jobs_error_mapper",
    "list_short_links_error_mapper",
    "list_social_connections_error_mapper",
    "list_tasks_error_mapper",
    "list_viral_trends_error_mapper",
    "list_webhook_deliveries_error_mapper",
    "list_webhooks_error_mapper",
    "list_workspace_members_error_mapper",
    "list_workspaces_error_mapper",
    "preview_destination_preset_error_mapper",
    "regenerate_analytics_insights_error_mapper",
    "remove_workspace_member_error_mapper",
    "respond_inbox_item_error_mapper",
    "revoke_client_review_link_error_mapper",
    "revoke_connect_link_error_mapper",
    "revoke_report_link_error_mapper",
    "revoke_workspace_invitation_error_mapper",
    "run_prompt_error_mapper",
    "search_brain_error_mapper",
    "trigger_content_automation_error_mapper",
    "update_analytics_insight_error_mapper",
    "update_brain_entry_error_mapper",
    "update_brand_profile_error_mapper",
    "update_calendar_event_error_mapper",
    "update_connect_link_error_mapper",
    "update_content_automation_error_mapper",
    "update_draft_error_mapper",
    "update_inbox_automation_error_mapper",
    "update_post_comment_error_mapper",
    "update_post_error_mapper",
    "update_report_schedule_error_mapper",
    "update_task_error_mapper",
    "update_white_label_config_error_mapper",
    "update_workspace_error_mapper",
    "update_workspace_member_error_mapper",
    "upload_media_error_mapper",
]
