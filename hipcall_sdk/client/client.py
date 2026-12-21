import requests

from hipcall_sdk.client.base import HipcallBaseClient
from hipcall_sdk.models import (
    ActivityCreate,
    ActivityLastSeenResponse,
    ActivityLastSeenUpdate,
    ActivityListResponse,
    ActivityResponse,
    ActivityTypeListResponse,
    AnnouncementCallCreate,
    AnnouncementCallResponse,
    AnnouncementCreate,
    AnnouncementListResponse,
    AnnouncementResponse,
    AppInstallationSettingsResponse,
    AppInstallationSettingsUpdate,
    AttributionCreate,
    AttributionResponse,
    BrandListResponse,
    BrandResponse,
    CallAndBridgeResponse,
    CallDealResponse,
    CallDealUpdate,
    CallDetailResponse,
    CallListResponse,
    CardCreate,
    CardListResponse,
    CardResponse,
    CommentCreate,
    CommentListResponse,
    CommentResponse,
    CompanyCreate,
    CompanyListResponse,
    CompanyResponse,
    CompanyUpdate,
    ConsentCreate,
    ConsentListResponse,
    ConsentResponse,
    ContactCenterAttributesResponse,
    ContactCreate,
    ContactListResponse,
    ContactResponse,
    ContactUpdate,
    ConversationListResponse,
    ConversationResponse,
    ConversationUpdate,
    CustomerPortalSessionCreate,
    CustomerPortalSessionResponse,
    CustomFieldDefinitionListResponse,
    DealAutomaticActionsUpdate,
    DealCreate,
    DealEndCreate,
    DealEndRemove,
    DealEndUpdate,
    DealLineEndEarlyCancel,
    DealLineEndEarlyCreate,
    DealLineItemsReplace,
    DealListResponse,
    DealLostRequest,
    DealPaymentTermsResponse,
    DealPaymentTermsUpdate,
    DealReopenRequest,
    DealResponse,
    DealStageUpdate,
    DealUpdate,
    DealWonRequest,
    DispositionListResponse,
    DispositionOnCallResponse,
    DispositionUpdate,
    EmailListResponse,
    EmailRequest,
    EmployeeSizeListResponse,
    ExtensionCall,
    ExtensionCallCreate,
    ExtensionListResponse,
    ExtensionResponse,
    GreetingListResponse,
    GreetingResponse,
    IdeaCommentCreate,
    IdeaCommentResponse,
    IdeaCreate,
    IdeaListResponse,
    IdeaMergeCreate,
    IdeaPublishRequest,
    IdeaResponse,
    IdeaStatusUpdate,
    IdeaTicketLinkCreate,
    IdeaUpdate,
    IdeaVoteCreate,
    InboxListResponse,
    InboxResponse,
    InboxUpdate,
    KnowledgeBaseArticleCreate,
    KnowledgeBaseArticleListResponse,
    KnowledgeBaseArticlePublish,
    KnowledgeBaseArticleResponse,
    KnowledgeBaseArticleSubmit,
    KnowledgeBaseArticleUpdate,
    KnowledgeBaseArticleUpsert,
    KnowledgeBaseCategoryCreate,
    KnowledgeBaseCategoryListResponse,
    KnowledgeBaseCategoryResponse,
    KnowledgeBaseCategoryUpdate,
    KnowledgeBaseListResponse,
    KnowledgeBaseOrderResponse,
    KnowledgeBaseOrderUpdate,
    KnowledgeBaseResponse,
    KnowledgeBaseReviewRequestResponse,
    KnowledgeBaseTextMatchCreate,
    KnowledgeBaseTextMatchResponse,
    KnowledgeBaseWorkingCopyResponse,
    KnowledgeBaseWorkingCopyUpdate,
    LifeCycleListResponse,
    LookupByEmailResponse,
    LookupByLinkedinResponse,
    LookupByPhoneResponse,
    LookupByWebsiteResponse,
    MediaCreate,
    MediaListResponse,
    MediaResponse,
    MediaUsagesResponse,
    MessageListResponse,
    MessageResponse,
    MobileDevice,
    MobileDeviceCreate,
    MobileDeviceDeleteResponse,
    MobileDeviceUpdate,
    MobileDeviceUpdateResponse,
    NumberListResponse,
    NumberOfferingListResponse,
    NumberResponse,
    PaymentCreate,
    PaymentDueResponse,
    PaymentDueUpdate,
    PaymentFulfillmentCreate,
    PaymentListResponse,
    PaymentRefundCreate,
    PaymentRefundResponse,
    PaymentRefundServiceInput,
    PaymentResponse,
    PaymentScheduleListResponse,
    PaymentVoidRequest,
    PhoneListResponse,
    PhoneRequest,
    PipelineListResponse,
    PriorAnswerRequest,
    PriorAnswerResponse,
    ProcedureListResponse,
    ProcedureResponse,
    ProductCategoryListResponse,
    ProductListResponse,
    ProductResponse,
    ProfileResponse,
    PushTokenCreate,
    PushTokenResponse,
    SectorListResponse,
    SipConnectionCreate,
    SipConnectionListResponse,
    SipConnectionResponse,
    SipConnectionUpdate,
    SipConnectionWithPasswordResponse,
    SipTokenCreate,
    SipTokenResponse,
    SourceListResponse,
    SpeedDialCreate,
    SpeedDialListResponse,
    SpeedDialResponse,
    SpeedDialUpdate,
    TagCreate,
    TagListResponse,
    TagResponse,
    TaskCreate,
    TaskDetailResponse,
    TaskListResponse,
    TaskResponse,
    TaskUpdate,
    TeamListResponse,
    TeamResponse,
    TemplateMessageCreate,
    TemplateMessageResponse,
    TextMessageCreate,
    TodayStatsResponse,
    UserListResponse,
    UserResponse,
    UserUpdate,
    VoicemailListResponse,
    VoicemailResponse,
    WebhookCreate,
    WebhookDeliveryListResponse,
    WebhookDeliveryResponse,
    WebhookEventTypeListResponse,
    WebhookListResponse,
    WebhookResendRangeRequest,
    WebhookResendRangeResponse,
    WebhookResendResponse,
    WebhookResponse,
    WebhookSecretResponse,
    WebhookUpdate,
)


class Client(HipcallBaseClient):
    def __init__(self, api_key: str, base_url: str | None = None):
        super().__init__(api_key, base_url)
        self.session = requests.Session()
        self.session.headers.update(self.get_default_headers())

    def get_call(self, call_id: str, date: str) -> CallDetailResponse:
        url = self.get_call_detail_url(call_id)
        params = {"date": date}
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CallDetailResponse(**data)

    def get_calls(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str = "started_at.desc",
        started_at_gte: str | None = None,
        started_at_lte: str | None = None,
        missing_call: bool | None = None,
        direction: str | None = None,
        call_duration_gte: int | None = None,
        call_duration_lte: int | None = None,
        user_id: int | None = None,
        team_id: int | None = None,
    ) -> CallListResponse:
        url = self.get_call_list_url()
        params = self.build_params(
            **{
                "limit": limit,
                "offset": offset,
                "sort": sort,
                "q": q,
                "started_at[gte]": started_at_gte,
                "started_at[lte]": started_at_lte,
                "missing_call[eq]": missing_call,
                "direction[eq]": direction,
                "call_duration[gte]": call_duration_gte,
                "call_duration[lte]": call_duration_lte,
                "user_id[eq]": user_id,
                "team_id[eq]": team_id,
            }
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CallListResponse(**data)

    def call_and_bridge(
        self,
        user_id: int,
        callee_number: str,
        ring_user_first: bool = True,
        call_masking: bool | None = None,
        call_masking_name: str | None = None,
    ) -> CallAndBridgeResponse:
        url = self.get_call_and_bridge_url(user_id)
        data = {"callee_number": callee_number, "ring_user_first": ring_user_first}
        if call_masking is not None:
            data["call_masking"] = call_masking
        if call_masking_name is not None:
            data["call_masking_name"] = call_masking_name
        response = self.session.post(url, json=data)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CallAndBridgeResponse(**data)

    def get_tasks(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str = "id.asc",
        assign_to_user_id: int | None = None,
        done: bool | None = None,
    ) -> TaskListResponse:
        url = self.get_task_list_url()
        params = self.build_params(
            **{
                "limit": limit,
                "offset": offset,
                "sort": sort,
                "q": q,
                "assign_to_user_id[eq]": assign_to_user_id,
                "done[eq]": done,
            }
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TaskListResponse(**data)

    def create_task(self, task: TaskCreate) -> TaskResponse:
        url = self.get_task_list_url()
        payload = {"data": task.model_dump(mode="json", exclude_unset=True)}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TaskResponse(**data)

    def get_task(self, task_id: int) -> TaskDetailResponse:
        url = self.get_task_detail_url(task_id)
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TaskDetailResponse(**data)

    def update_task(self, task_id: int, body: TaskUpdate) -> TaskResponse:
        """Update a task."""
        url = f"{self.base_url}/api/v3/tasks/{task_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TaskResponse(**data)

    def get_task_comments(
        self,
        task_id: int,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> CommentListResponse:
        """List comments on a task."""
        url = f"{self.base_url}/api/v3/tasks/{task_id}/comments"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentListResponse(**data)

    def create_task_comment(self, task_id: int, body: CommentCreate) -> CommentResponse:
        """Add a comment to a task."""
        url = f"{self.base_url}/api/v3/tasks/{task_id}/comments"
        payload = {"data": body.model_dump(mode="json", exclude_unset=True)}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentResponse(**data)

    def get_task_tags(
        self, task_id: int, limit: int = 10, offset: int = 0
    ) -> TagListResponse:
        """List tags on a task."""
        url = f"{self.base_url}/api/v3/tasks/{task_id}/tags"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagListResponse(**data)

    def add_task_tag(self, task_id: int, body: TagCreate) -> TagResponse:
        """Add a tag to a task."""
        url = f"{self.base_url}/api/v3/tasks/{task_id}/tags"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagResponse(**data)

    def delete_task_tag(self, task_id: int, tag_id: int) -> None:
        """Remove a tag from a task."""
        url = f"{self.base_url}/api/v3/tasks/{task_id}/tags/{tag_id}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_call_comments(
        self,
        call_id: str,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> CommentListResponse:
        """List comments on a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/comments"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentListResponse(**data)

    def create_call_comment(self, call_id: str, body: CommentCreate) -> CommentResponse:
        """Add a comment to a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/comments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentResponse(**data)

    def get_call_tags(
        self, call_id: str, limit: int = 10, offset: int = 0
    ) -> TagListResponse:
        """List tags on a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/tags"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagListResponse(**data)

    def add_call_tag(self, call_id: str, body: TagCreate) -> TagResponse:
        """Add a tag to a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/tags"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagResponse(**data)

    def delete_call_tag(self, call_id: str, tag_id: int) -> None:
        """Remove a tag from a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/tags/{tag_id}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_call_cards(self, call_id: str) -> CardListResponse:
        """List cards sent during a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/cards"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CardListResponse(**data)

    def create_call_card(self, call_id: str, body: CardCreate) -> CardResponse:
        """Send a card to a live call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/cards"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CardResponse(**data)

    def get_call_disposition(self, call_id: str) -> DispositionOnCallResponse:
        """Get the disposition set on a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/disposition"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DispositionOnCallResponse(**data)

    def set_call_disposition(
        self, call_id: str, body: DispositionUpdate
    ) -> DispositionOnCallResponse:
        """Set or replace a call's disposition."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/disposition"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DispositionOnCallResponse(**data)

    def get_dispositions(
        self,
        direction: str | None = None,
        outcome: str | None = None,
        active: bool | None = None,
        call_uuid: str | None = None,
    ) -> DispositionListResponse:
        """List call dispositions."""
        url = f"{self.base_url}/api/v3/dispositions"
        params = self.build_params(
            direction=direction, outcome=outcome, active=active, call_uuid=call_uuid
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DispositionListResponse(**data)

    def get_extensions(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> ExtensionListResponse:
        """List extensions."""
        url = f"{self.base_url}/api/v3/extensions"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ExtensionListResponse(**data)

    def get_extension(self, extension_id: int) -> ExtensionResponse:
        """Get an extension by ID."""
        url = f"{self.base_url}/api/v3/extensions/{extension_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ExtensionResponse(**data)

    def call_extension(
        self, extension_id: int, body: ExtensionCallCreate
    ) -> ExtensionCall:
        """Place an outbound call from an extension."""
        url = f"{self.base_url}/api/v3/extensions/{extension_id}/call"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ExtensionCall(**data)

    def get_greetings(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> GreetingListResponse:
        """List greetings."""
        url = f"{self.base_url}/api/v3/greetings"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return GreetingListResponse(**data)

    def get_greeting(self, greeting_id: int) -> GreetingResponse:
        """Get a greeting by ID."""
        url = f"{self.base_url}/api/v3/greetings/{greeting_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return GreetingResponse(**data)

    def get_numbers(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> NumberListResponse:
        """List phone numbers."""
        url = f"{self.base_url}/api/v3/numbers"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return NumberListResponse(**data)

    def get_number(self, number_id: int) -> NumberResponse:
        """Get a phone number by ID."""
        url = f"{self.base_url}/api/v3/numbers/{number_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return NumberResponse(**data)

    def get_teams(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> TeamListResponse:
        """List teams."""
        url = f"{self.base_url}/api/v3/teams"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TeamListResponse(**data)

    def get_team(self, team_id: int) -> TeamResponse:
        """Get a team by ID."""
        url = f"{self.base_url}/api/v3/teams/{team_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TeamResponse(**data)

    def get_voicemails(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> VoicemailListResponse:
        """List voicemails."""
        url = f"{self.base_url}/api/v3/voicemails"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return VoicemailListResponse(**data)

    def get_voicemail(self, voicemail_id: int) -> VoicemailResponse:
        """Get a voicemail by ID."""
        url = f"{self.base_url}/api/v3/voicemails/{voicemail_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return VoicemailResponse(**data)

    def get_users(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> UserListResponse:
        """List users."""
        url = f"{self.base_url}/api/v3/users"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return UserListResponse(**data)

    def get_user(self, user_id: int) -> UserResponse:
        """Get a user by ID."""
        url = f"{self.base_url}/api/v3/users/{user_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return UserResponse(**data)

    def update_user(self, user_id: int, body: UserUpdate) -> UserResponse:
        """Update a user."""
        url = f"{self.base_url}/api/v3/users/{user_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return UserResponse(**data)

    def get_user_today_stats(self, user_id: int) -> TodayStatsResponse:
        """Get today's statistics for a user."""
        url = f"{self.base_url}/api/v3/users/{user_id}/stats/today"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TodayStatsResponse(**data)

    def get_profile(self) -> ProfileResponse:
        """Get the authenticated user's profile."""
        url = f"{self.base_url}/api/v3/profile"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ProfileResponse(**data)

    def get_profile_today_stats(self) -> TodayStatsResponse:
        """Get today's statistics for the caller."""
        url = f"{self.base_url}/api/v3/profile/stats/today"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TodayStatsResponse(**data)

    def get_contacts(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> ContactListResponse:
        """List contacts."""
        url = f"{self.base_url}/api/v3/contacts"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactListResponse(**data)

    def create_contact(self, body: ContactCreate) -> ContactResponse:
        """Create a contact."""
        url = f"{self.base_url}/api/v3/contacts"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactResponse(**data)

    def get_contact(self, contact_id: int) -> ContactResponse:
        """Get a contact by ID."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactResponse(**data)

    def update_contact(self, contact_id: int, body: ContactUpdate) -> ContactResponse:
        """Update a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactResponse(**data)

    def get_contact_by_external_id(self, external_id: str) -> ContactResponse:
        """Get a contact by external ID."""
        url = f"{self.base_url}/api/v3/contacts/by-external-id/{external_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactResponse(**data)

    def assign_contact(
        self, contact_id: int, assign_to_user_id: int | None
    ) -> ContactResponse:
        """Assign a contact to a user. Pass None to unassign."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/assign"
        payload = {"assign_to_user_id": assign_to_user_id}
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactResponse(**data)

    def get_contact_custom_fields(
        self, active: bool | None = None
    ) -> CustomFieldDefinitionListResponse:
        """List contact custom field definitions."""
        url = f"{self.base_url}/api/v3/contacts/custom-fields"
        params = self.build_params(active=active)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CustomFieldDefinitionListResponse(**data)

    def get_contact_comments(
        self,
        contact_id: int,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> CommentListResponse:
        """List comments on a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/comments"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentListResponse(**data)

    def create_contact_comment(
        self, contact_id: int, body: CommentCreate
    ) -> CommentResponse:
        """Add a comment to a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/comments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentResponse(**data)

    def get_contact_consents(self, contact_id: int) -> ConsentListResponse:
        """List a contact's consent history."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/consent"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ConsentListResponse(**data)

    def create_contact_consent(
        self, contact_id: int, body: ConsentCreate
    ) -> ConsentResponse:
        """Record advertising consent on a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/consent"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ConsentResponse(**data)

    def add_contact_emails(
        self, contact_id: int, body: EmailRequest
    ) -> EmailListResponse:
        """Add email addresses to a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/emails"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return EmailListResponse(**data)

    def delete_contact_email(self, contact_id: int, email: str) -> None:
        """Remove an email address from a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/emails/{email}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def add_contact_phones(
        self, contact_id: int, body: PhoneRequest
    ) -> PhoneListResponse:
        """Add phone numbers to a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/phones"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PhoneListResponse(**data)

    def delete_contact_phone(self, contact_id: int, number: str) -> None:
        """Remove a phone number from a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/phones/{number}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_contact_tags(
        self, contact_id: int, limit: int = 10, offset: int = 0
    ) -> TagListResponse:
        """List tags on a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/tags"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagListResponse(**data)

    def add_contact_tag(self, contact_id: int, body: TagCreate) -> TagResponse:
        """Add a tag to a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/tags"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagResponse(**data)

    def delete_contact_tag(self, contact_id: int, tag_id: int) -> None:
        """Remove a tag from a contact."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/tags/{tag_id}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_companies(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> CompanyListResponse:
        """List companies."""
        url = f"{self.base_url}/api/v3/companies"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CompanyListResponse(**data)

    def create_company(self, body: CompanyCreate) -> CompanyResponse:
        """Create a company."""
        url = f"{self.base_url}/api/v3/companies"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CompanyResponse(**data)

    def get_company(self, company_id: int) -> CompanyResponse:
        """Get a company by ID."""
        url = f"{self.base_url}/api/v3/companies/{company_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CompanyResponse(**data)

    def update_company(self, company_id: int, body: CompanyUpdate) -> CompanyResponse:
        """Update a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CompanyResponse(**data)

    def get_company_by_external_id(self, external_id: str) -> CompanyResponse:
        """Get a company by external ID."""
        url = f"{self.base_url}/api/v3/companies/by-external-id/{external_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CompanyResponse(**data)

    def assign_company(
        self, company_id: int, assign_to_user_id: int | None
    ) -> CompanyResponse:
        """Assign a company to a user. Pass None to unassign."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/assign"
        payload = {"assign_to_user_id": assign_to_user_id}
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CompanyResponse(**data)

    def get_company_custom_fields(
        self, active: bool | None = None
    ) -> CustomFieldDefinitionListResponse:
        """List company custom field definitions."""
        url = f"{self.base_url}/api/v3/companies/custom-fields"
        params = self.build_params(active=active)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CustomFieldDefinitionListResponse(**data)

    def get_company_comments(
        self,
        company_id: int,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> CommentListResponse:
        """List comments on a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/comments"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentListResponse(**data)

    def create_company_comment(
        self, company_id: int, body: CommentCreate
    ) -> CommentResponse:
        """Add a comment to a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/comments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentResponse(**data)

    def add_company_emails(
        self, company_id: int, body: EmailRequest
    ) -> EmailListResponse:
        """Add email addresses to a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/emails"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return EmailListResponse(**data)

    def delete_company_email(self, company_id: int, email: str) -> None:
        """Remove an email address from a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/emails/{email}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def add_company_phones(
        self, company_id: int, body: PhoneRequest
    ) -> PhoneListResponse:
        """Add phone numbers to a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/phones"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PhoneListResponse(**data)

    def delete_company_phone(self, company_id: int, number: str) -> None:
        """Remove a phone number from a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/phones/{number}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_company_tags(
        self, company_id: int, limit: int = 10, offset: int = 0
    ) -> TagListResponse:
        """List tags on a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/tags"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagListResponse(**data)

    def add_company_tag(self, company_id: int, body: TagCreate) -> TagResponse:
        """Add a tag to a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/tags"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagResponse(**data)

    def delete_company_tag(self, company_id: int, tag_id: int) -> None:
        """Remove a tag from a company."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/tags/{tag_id}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_employee_sizes(self) -> EmployeeSizeListResponse:
        """List employee-size bands."""
        url = f"{self.base_url}/api/v3/employee-sizes"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return EmployeeSizeListResponse(**data)

    def get_life_cycles(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> LifeCycleListResponse:
        """List life cycle values."""
        url = f"{self.base_url}/api/v3/life-cycles"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return LifeCycleListResponse(**data)

    def get_sectors(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> SectorListResponse:
        """List sector values."""
        url = f"{self.base_url}/api/v3/sectors"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SectorListResponse(**data)

    def get_sources(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> SourceListResponse:
        """List traction channel (source) values."""
        url = f"{self.base_url}/api/v3/sources"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SourceListResponse(**data)

    def get_contact_center_attributes(self) -> ContactCenterAttributesResponse:
        """List all contact-centre attributes in one call."""
        url = f"{self.base_url}/api/v3/contact-center/attributes"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ContactCenterAttributesResponse(**data)

    def lookup_by_email(self, email: str) -> LookupByEmailResponse:
        """Look up contacts and companies by email address."""
        url = f"{self.base_url}/api/v3/lookup/by_email"
        params = self.build_params(email=email)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return LookupByEmailResponse(**data)

    def lookup_by_phone(self, number: str) -> LookupByPhoneResponse:
        """Look up contacts and companies by phone number."""
        url = f"{self.base_url}/api/v3/lookup/by_phone"
        params = self.build_params(number=number)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return LookupByPhoneResponse(**data)

    def get_tags(
        self,
        type: str | None = None,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> TagListResponse:
        """List tags. `type` is one of contact_centre, communication, task, ticket, content, deal."""
        url = f"{self.base_url}/api/v3/tags"
        params = self.build_params(
            type=type, limit=limit, offset=offset, q=q, sort=sort
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TagListResponse(**data)

    def get_inboxes(
        self, limit: int = 10, offset: int = 0, q: str | None = None
    ) -> InboxListResponse:
        """List inboxes."""
        url = f"{self.base_url}/api/v3/inbox"
        params = self.build_params(limit=limit, offset=offset, q=q)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return InboxListResponse(**data)

    def get_inbox(self, inbox_id: str) -> InboxResponse:
        """Get an inbox."""
        url = f"{self.base_url}/api/v3/inbox/{inbox_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return InboxResponse(**data)

    def update_inbox(self, inbox_id: str, body: InboxUpdate) -> InboxResponse:
        """Update an inbox."""
        url = f"{self.base_url}/api/v3/inbox/{inbox_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return InboxResponse(**data)

    def get_conversations(
        self,
        status_in: str | None = None,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> ConversationListResponse:
        """List conversations. `status_in` is a comma-separated list of statuses."""
        url = f"{self.base_url}/api/v3/conversations"
        params = self.build_params(
            **{
                "status[in]": status_in,
                "limit": limit,
                "offset": offset,
                "q": q,
                "sort": sort,
            }
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ConversationListResponse(**data)

    def get_conversation(self, conversation_id: str, date: str) -> ConversationResponse:
        """Get a conversation by ID. `date` (UTC, %Y-%m-%d) is required by the API spec."""
        url = f"{self.base_url}/api/v3/conversations/{conversation_id}"
        params = self.build_params(date=date)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ConversationResponse(**data)

    def update_conversation(
        self, conversation_id: str, body: ConversationUpdate
    ) -> ConversationResponse:
        """Update a conversation."""
        url = f"{self.base_url}/api/v3/conversations/{conversation_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ConversationResponse(**data)

    def get_conversation_messages(
        self, conversation_id: str, limit: int = 10, offset: int = 0
    ) -> MessageListResponse:
        """List messages in a conversation."""
        url = f"{self.base_url}/api/v3/conversations/{conversation_id}/messages"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MessageListResponse(**data)

    def send_text_message(
        self, conversation_id: str, body: TextMessageCreate
    ) -> MessageResponse:
        """Send a text message to a conversation."""
        url = f"{self.base_url}/api/v3/conversations/{conversation_id}/messages/text"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MessageResponse(**data)

    def send_template_message(
        self, inbox_id: str, body: TemplateMessageCreate
    ) -> TemplateMessageResponse:
        """Send a WhatsApp template message."""
        url = f"{self.base_url}/api/v3/inbox/{inbox_id}/messages/template"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TemplateMessageResponse(**data)

    def get_template_message(
        self, inbox_id: str, template_message_id: str
    ) -> TemplateMessageResponse:
        """Get a template send record."""
        url = f"{self.base_url}/api/v3/inbox/{inbox_id}/messages/template/{template_message_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return TemplateMessageResponse(**data)

    def get_deals(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> DealListResponse:
        """List deals."""
        url = f"{self.base_url}/api/v3/deals"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealListResponse(**data)

    def get_deal(self, deal_id: int) -> DealResponse:
        """Get a deal by ID."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def get_deal_comments(
        self,
        deal_id: int,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> CommentListResponse:
        """List comments on a deal."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/comments"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentListResponse(**data)

    def create_deal_comment(self, deal_id: int, body: CommentCreate) -> CommentResponse:
        """Add a comment to a deal."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/comments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CommentResponse(**data)

    def get_procedures(self) -> ProcedureListResponse:
        """List published procedures."""
        url = f"{self.base_url}/api/v3/procedures"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ProcedureListResponse(**data)

    def get_procedure(self, procedure_uuid: str) -> ProcedureResponse:
        """Get a published procedure by UUID."""
        url = f"{self.base_url}/api/v3/procedures/{procedure_uuid}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ProcedureResponse(**data)

    def register_mobile_device(self, body: MobileDeviceCreate) -> MobileDevice:
        """Register a mobile device."""
        url = f"{self.base_url}/api/v3/mobile/devices"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MobileDevice(**data)

    def update_mobile_device(
        self, device_id: str, body: MobileDeviceUpdate
    ) -> MobileDeviceUpdateResponse:
        """Update mobile device settings."""
        url = f"{self.base_url}/api/v3/mobile/devices/{device_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MobileDeviceUpdateResponse(**data)

    def delete_mobile_device(self, device_id: str) -> MobileDeviceDeleteResponse:
        """Unregister a mobile device."""
        url = f"{self.base_url}/api/v3/mobile/devices/{device_id}"
        response = self.session.delete(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MobileDeviceDeleteResponse(**data)

    def register_push_token(self, body: PushTokenCreate) -> PushTokenResponse:
        """Register a push notification token."""
        url = f"{self.base_url}/api/v3/push/token"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PushTokenResponse(**data)

    def delete_push_token(self) -> None:
        """Delete a push notification token."""
        url = f"{self.base_url}/api/v3/push/token"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def create_sip_token(
        self, request: SipTokenCreate | None = None
    ) -> SipTokenResponse:
        """Generate a SIP JWT token."""
        url = f"{self.base_url}/api/v3/sip/token"
        payload = request.model_dump(mode="json", exclude_unset=True) if request else {}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SipTokenResponse(**data)

    def create_attribution(self, body: AttributionCreate) -> AttributionResponse:
        """Record an attribution event."""
        url = f"{self.base_url}/api/v3/attribution"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return AttributionResponse(**data)

    # ==========================================
    # ACTIVITIES
    # ==========================================

    def create_activity(self, body: ActivityCreate) -> ActivityResponse:
        """Record an activity."""
        url = f"{self.base_url}/api/v3/activities"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityResponse(**data)

    def get_activity_types(self) -> ActivityTypeListResponse:
        """List activity types."""
        url = f"{self.base_url}/api/v3/activity-types"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityTypeListResponse(**data)

    def get_company_activities(
        self,
        company_id: int,
        limit: int = 25,
        cursor: str | None = None,
        types: str | None = None,
    ) -> ActivityListResponse:
        """List a company's activities."""
        url = f"{self.base_url}/api/v3/companies/{company_id}/activities"
        params = self.build_params(limit=limit, cursor=cursor, types=types)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityListResponse(**data)

    def get_contact_activities(
        self,
        contact_id: int,
        limit: int = 25,
        cursor: str | None = None,
        types: str | None = None,
    ) -> ActivityListResponse:
        """List a contact's activities."""
        url = f"{self.base_url}/api/v3/contacts/{contact_id}/activities"
        params = self.build_params(limit=limit, cursor=cursor, types=types)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityListResponse(**data)

    def get_deal_activities(
        self,
        deal_id: int,
        limit: int = 25,
        cursor: str | None = None,
        types: str | None = None,
    ) -> ActivityListResponse:
        """List a deal's activities."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/activities"
        params = self.build_params(limit=limit, cursor=cursor, types=types)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityListResponse(**data)

    def get_my_activities(
        self,
        limit: int = 25,
        cursor: str | None = None,
        types: str | None = None,
    ) -> ActivityListResponse:
        """List activities on records assigned to you."""
        url = f"{self.base_url}/api/v3/me/activities"
        params = self.build_params(limit=limit, cursor=cursor, types=types)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityListResponse(**data)

    def get_my_activities_last_seen(self) -> ActivityLastSeenResponse:
        """Get your activity feed read position."""
        url = f"{self.base_url}/api/v3/me/activities/last_seen"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityLastSeenResponse(**data)

    def update_my_activities_last_seen(
        self, body: ActivityLastSeenUpdate
    ) -> ActivityLastSeenResponse:
        """Set your activity feed read position."""
        url = f"{self.base_url}/api/v3/me/activities/last_seen"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ActivityLastSeenResponse(**data)

    # ==========================================
    # APP INSTALLATIONS
    # ==========================================

    def update_app_installation_settings(
        self, installation_uuid: str, body: AppInstallationSettingsUpdate
    ) -> AppInstallationSettingsResponse:
        """Record an app installation's settings."""
        url = f"{self.base_url}/api/v3/app-installations/{installation_uuid}/settings"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return AppInstallationSettingsResponse(**data)

    # ==========================================
    # KNOWLEDGE BASE & MEDIA
    # ==========================================

    def get_contents(self) -> KnowledgeBaseListResponse:
        """List knowledge bases."""
        url = f"{self.base_url}/api/v3/contents"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseListResponse(**data)

    def get_content(self, content_id: int) -> KnowledgeBaseResponse:
        """Get a knowledge base."""
        url = f"{self.base_url}/api/v3/contents/{content_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseResponse(**data)

    def get_content_categories(
        self, content_id: int
    ) -> KnowledgeBaseCategoryListResponse:
        """List knowledge base categories."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/categories"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseCategoryListResponse(**data)

    def create_content_category(
        self, content_id: int, body: KnowledgeBaseCategoryCreate
    ) -> KnowledgeBaseCategoryResponse:
        """Create a knowledge base category."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/categories"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseCategoryResponse(**data)

    def reorder_content_categories(
        self, content_id: int, body: KnowledgeBaseOrderUpdate
    ) -> KnowledgeBaseCategoryListResponse:
        """Reorder knowledge base categories."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/categories/order"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseCategoryListResponse(**data)

    def update_category(
        self, category_id: int, body: KnowledgeBaseCategoryUpdate
    ) -> KnowledgeBaseCategoryResponse:
        """Update a knowledge base category."""
        url = f"{self.base_url}/api/v3/categories/{category_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseCategoryResponse(**data)

    def reorder_category_articles(
        self, category_id: int, body: KnowledgeBaseOrderUpdate
    ) -> KnowledgeBaseOrderResponse:
        """Reorder a category's articles."""
        url = f"{self.base_url}/api/v3/categories/{category_id}/articles/order"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseOrderResponse(**data)

    def get_content_articles(
        self,
        content_id: int,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        category_id: int | None = None,
        status: str | None = None,
        external_key: str | None = None,
    ) -> KnowledgeBaseArticleListResponse:
        """List knowledge base articles."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/articles"
        params = self.build_params(
            **{
                "limit": limit,
                "offset": offset,
                "q": q,
                "category_id[eq]": category_id,
                "status[eq]": status,
                "external_key[eq]": external_key,
            }
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseArticleListResponse(**data)

    def create_content_article(
        self, content_id: int, body: KnowledgeBaseArticleCreate
    ) -> KnowledgeBaseArticleResponse:
        """Create a knowledge base article."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/articles"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseArticleResponse(**data)

    def upsert_content_article_by_key(
        self,
        content_id: int,
        external_key: str,
        body: KnowledgeBaseArticleUpsert,
    ) -> KnowledgeBaseArticleResponse:
        """Create or update a knowledge base article by key."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/articles/by-key/{external_key}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseArticleResponse(**data)

    def match_content_article_texts(
        self, content_id: int, body: KnowledgeBaseTextMatchCreate
    ) -> KnowledgeBaseTextMatchResponse:
        """List articles that contain interface texts."""
        url = f"{self.base_url}/api/v3/contents/{content_id}/articles/text-matches"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseTextMatchResponse(**data)

    def get_article(self, article_id: int) -> KnowledgeBaseArticleResponse:
        """Get a knowledge base article."""
        url = f"{self.base_url}/api/v3/articles/{article_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseArticleResponse(**data)

    def update_article(
        self, article_id: int, body: KnowledgeBaseArticleUpdate
    ) -> KnowledgeBaseArticleResponse:
        """Update a knowledge base article."""
        url = f"{self.base_url}/api/v3/articles/{article_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseArticleResponse(**data)

    def publish_article(
        self,
        article_id: int,
        body: KnowledgeBaseArticlePublish | None = None,
    ) -> KnowledgeBaseArticleResponse:
        """Publish a knowledge base article."""
        url = f"{self.base_url}/api/v3/articles/{article_id}/publish"
        payload = body.model_dump(mode="json", exclude_unset=True) if body else {}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseArticleResponse(**data)

    def submit_article(
        self, article_id: int, body: KnowledgeBaseArticleSubmit
    ) -> KnowledgeBaseReviewRequestResponse:
        """Submit an article for review."""
        url = f"{self.base_url}/api/v3/articles/{article_id}/submit"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseReviewRequestResponse(**data)

    def withdraw_article_submission(self, article_id: int) -> None:
        """Withdraw an article's review request."""
        url = f"{self.base_url}/api/v3/articles/{article_id}/submit"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_article_working_copy(
        self, article_id: int
    ) -> KnowledgeBaseWorkingCopyResponse:
        """Get an article's working copy."""
        url = f"{self.base_url}/api/v3/articles/{article_id}/working-copy"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseWorkingCopyResponse(**data)

    def update_article_working_copy(
        self, article_id: int, body: KnowledgeBaseWorkingCopyUpdate
    ) -> KnowledgeBaseWorkingCopyResponse:
        """Update an article's working copy."""
        url = f"{self.base_url}/api/v3/articles/{article_id}/working-copy"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return KnowledgeBaseWorkingCopyResponse(**data)

    def delete_article_working_copy(self, article_id: int) -> None:
        """Discard an article's working copy."""
        url = f"{self.base_url}/api/v3/articles/{article_id}/working-copy"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def get_media_list(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
    ) -> MediaListResponse:
        """List media."""
        url = f"{self.base_url}/api/v3/media"
        params = self.build_params(limit=limit, offset=offset, q=q)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MediaListResponse(**data)

    def create_media(self, body: MediaCreate) -> MediaResponse:
        """Upload an image."""
        url = f"{self.base_url}/api/v3/media"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MediaResponse(**data)

    def get_media(self, media_uuid: str) -> MediaResponse:
        """Get a media file."""
        url = f"{self.base_url}/api/v3/media/{media_uuid}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MediaResponse(**data)

    def get_media_usages(self, media_uuid: str) -> MediaUsagesResponse:
        """List media usages."""
        url = f"{self.base_url}/api/v3/media/{media_uuid}/usages"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return MediaUsagesResponse(**data)

    # ==========================================
    # BRANDS
    # ==========================================

    def get_brands(self) -> BrandListResponse:
        """List brands."""
        url = f"{self.base_url}/api/v3/brands"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return BrandListResponse(**data)

    def get_brand(self, brand_id: int) -> BrandResponse:
        """Get a brand."""
        url = f"{self.base_url}/api/v3/brands/{brand_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return BrandResponse(**data)

    # ==========================================
    # CALLS & TELEPHONY
    # ==========================================

    def create_announcement_call(
        self, body: AnnouncementCallCreate
    ) -> AnnouncementCallResponse:
        """Place an announcement call."""
        url = f"{self.base_url}/api/v3/calls/announcement"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return AnnouncementCallResponse(**data)

    def get_call_deal(self, call_id: str) -> CallDealResponse:
        """Get the deal of a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/deal"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CallDealResponse(**data)

    def set_call_deal(self, call_id: str, body: CallDealUpdate) -> CallDealResponse:
        """Set the deal of a call."""
        url = f"{self.base_url}/api/v3/calls/{call_id}/deal"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CallDealResponse(**data)

    def get_number_offerings(
        self,
        country: str | None = None,
        number_type: str | None = None,
        locale: str | None = None,
    ) -> NumberOfferingListResponse:
        """List numbers for sale."""
        url = f"{self.base_url}/api/v3/numbers/offerings"
        params = self.build_params(
            country=country, number_type=number_type, locale=locale
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return NumberOfferingListResponse(**data)

    def get_sip_connections(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
    ) -> SipConnectionListResponse:
        """List SIP connections."""
        url = f"{self.base_url}/api/v3/sip-connections"
        params = self.build_params(limit=limit, offset=offset, q=q, sort=sort)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SipConnectionListResponse(**data)

    def create_sip_connection(
        self, body: SipConnectionCreate
    ) -> SipConnectionWithPasswordResponse:
        """Create a SIP connection."""
        url = f"{self.base_url}/api/v3/sip-connections"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SipConnectionWithPasswordResponse(**data)

    def get_sip_connection(self, sip_connection_id: int) -> SipConnectionResponse:
        """Get a SIP connection."""
        url = f"{self.base_url}/api/v3/sip-connections/{sip_connection_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SipConnectionResponse(**data)

    def update_sip_connection(
        self, sip_connection_id: int, body: SipConnectionUpdate
    ) -> SipConnectionResponse:
        """Update a SIP connection."""
        url = f"{self.base_url}/api/v3/sip-connections/{sip_connection_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SipConnectionResponse(**data)

    def reset_sip_connection_password(
        self, sip_connection_id: int
    ) -> SipConnectionWithPasswordResponse:
        """Generate a new password for a SIP connection."""
        url = (
            f"{self.base_url}/api/v3/sip-connections/{sip_connection_id}/reset-password"
        )
        response = self.session.post(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SipConnectionWithPasswordResponse(**data)

    def get_speed_dials(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        state: str | None = None,
        sort: str | None = None,
    ) -> SpeedDialListResponse:
        """List speed dials."""
        url = f"{self.base_url}/api/v3/speed-dials"
        params = self.build_params(
            limit=limit, offset=offset, q=q, state=state, sort=sort
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SpeedDialListResponse(**data)

    def create_speed_dial(self, body: SpeedDialCreate) -> SpeedDialResponse:
        """Create a speed dial."""
        url = f"{self.base_url}/api/v3/speed-dials"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SpeedDialResponse(**data)

    def get_speed_dial(self, speed_dial_id: str) -> SpeedDialResponse:
        """Get a speed dial."""
        url = f"{self.base_url}/api/v3/speed-dials/{speed_dial_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SpeedDialResponse(**data)

    def update_speed_dial(
        self, speed_dial_id: str, body: SpeedDialUpdate
    ) -> SpeedDialResponse:
        """Update a speed dial."""
        url = f"{self.base_url}/api/v3/speed-dials/{speed_dial_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return SpeedDialResponse(**data)

    # ==========================================
    # LOOKUP
    # ==========================================

    def lookup_by_linkedin(self, url: str) -> LookupByLinkedinResponse:
        """Look up a record by LinkedIn address."""
        endpoint = f"{self.base_url}/api/v3/lookup/by_linkedin"
        params = self.build_params(url=url)
        response = self.session.get(endpoint, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return LookupByLinkedinResponse(**data)

    def lookup_by_website(self, url: str) -> LookupByWebsiteResponse:
        """Look up a company by website address."""
        endpoint = f"{self.base_url}/api/v3/lookup/by_website"
        params = self.build_params(url=url)
        response = self.session.get(endpoint, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return LookupByWebsiteResponse(**data)

    # ==========================================
    # SALES: PIPELINES, PRODUCTS, DEALS, PAYMENTS
    # ==========================================

    def get_pipelines(self) -> PipelineListResponse:
        """List pipelines."""
        url = f"{self.base_url}/api/v3/pipelines"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PipelineListResponse(**data)

    def get_product_categories(
        self, limit: int = 10, offset: int = 0
    ) -> ProductCategoryListResponse:
        """List product categories."""
        url = f"{self.base_url}/api/v3/product-categories"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ProductCategoryListResponse(**data)

    def get_products(
        self,
        limit: int = 10,
        offset: int = 0,
        q: str | None = None,
        sort: str | None = None,
        active: bool | None = None,
        code: str | None = None,
        external_id: str | None = None,
        category_id: int | None = None,
    ) -> ProductListResponse:
        """List products."""
        url = f"{self.base_url}/api/v3/products"
        params = self.build_params(
            **{
                "limit": limit,
                "offset": offset,
                "q": q,
                "sort": sort,
                "active[eq]": active,
                "code[eq]": code,
                "external_id[eq]": external_id,
                "category_id[eq]": category_id,
            }
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ProductListResponse(**data)

    def get_product(self, product_id: int) -> ProductResponse:
        """Get a product."""
        url = f"{self.base_url}/api/v3/products/{product_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return ProductResponse(**data)

    def create_deal(self, body: DealCreate) -> DealResponse:
        """Create a deal."""
        url = f"{self.base_url}/api/v3/deals"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def update_deal(self, deal_id: int, body: DealUpdate) -> DealResponse:
        """Update a deal."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def get_deal_custom_fields(
        self, active: bool | None = None
    ) -> CustomFieldDefinitionListResponse:
        """List deal custom field definitions."""
        url = f"{self.base_url}/api/v3/deals/custom-fields"
        params = self.build_params(active=active)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CustomFieldDefinitionListResponse(**data)

    def update_deal_line_items(
        self, deal_id: int, body: DealLineItemsReplace
    ) -> DealResponse:
        """Set a deal's line items."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/line-items"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def set_deal_stage(self, deal_id: int, body: DealStageUpdate) -> DealResponse:
        """Set a deal's stage."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/stage"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def mark_deal_won(
        self, deal_id: int, body: DealWonRequest | None = None
    ) -> DealResponse:
        """Mark a deal as won."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/won"
        payload = body.model_dump(mode="json", exclude_unset=True) if body else {}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def mark_deal_lost(
        self, deal_id: int, body: DealLostRequest | None = None
    ) -> DealResponse:
        """Mark a deal as lost."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/lost"
        payload = body.model_dump(mode="json", exclude_unset=True) if body else {}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def reopen_deal(
        self, deal_id: int, body: DealReopenRequest | None = None
    ) -> DealResponse:
        """Reopen a deal."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/reopen"
        payload = body.model_dump(mode="json", exclude_unset=True) if body else {}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def create_deal_end(self, deal_id: int, body: DealEndCreate) -> DealResponse:
        """End a deal's subscription."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/end"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def update_deal_end(self, deal_id: int, body: DealEndUpdate) -> DealResponse:
        """Update a deal's end."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/end"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def remove_deal_end(self, deal_id: int, body: DealEndRemove) -> DealResponse:
        """Remove a deal's end."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/end/remove"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def get_deal_payment_schedule(
        self,
        deal_id: int,
        status: str | None = None,
        due_after: str | None = None,
        due_before: str | None = None,
        limit: int = 10,
        offset: int = 0,
    ) -> PaymentScheduleListResponse:
        """List a deal's payment schedule."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payment-schedule"
        params = self.build_params(
            status=status,
            due_after=due_after,
            due_before=due_before,
            limit=limit,
            offset=offset,
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentScheduleListResponse(**data)

    def set_deal_payment_schedule_prior_answer(
        self, deal_id: int, body: PriorAnswerRequest
    ) -> PriorAnswerResponse:
        """Set the answer for periods before the payment schedule."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payment-schedule/prior-answer"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PriorAnswerResponse(**data)

    def update_deal_payment_due(
        self, deal_id: int, due_id: int, body: PaymentDueUpdate
    ) -> PaymentDueResponse:
        """Update a payment due."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payment-schedule/{due_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentDueResponse(**data)

    def create_deal_payment_due_fulfillment(
        self, deal_id: int, due_id: int, body: PaymentFulfillmentCreate
    ) -> PaymentDueResponse:
        """Record a payment due as processed."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payment-schedule/{due_id}/fulfillments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentDueResponse(**data)

    def get_deal_payments(
        self,
        deal_id: int,
        paid_after: str | None = None,
        paid_before: str | None = None,
        status: str | None = None,
        voided: bool | None = None,
        source: str | None = None,
        external_id: str | None = None,
        limit: int = 10,
        offset: int = 0,
    ) -> PaymentListResponse:
        """List a deal's payments."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payments"
        params = self.build_params(
            paid_after=paid_after,
            paid_before=paid_before,
            status=status,
            voided=voided,
            source=source,
            external_id=external_id,
            limit=limit,
            offset=offset,
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentListResponse(**data)

    def create_deal_payment(self, deal_id: int, body: PaymentCreate) -> PaymentResponse:
        """Record a payment."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentResponse(**data)

    def create_deal_payment_refund(
        self, deal_id: int, payment_id: int, body: PaymentRefundCreate
    ) -> PaymentRefundResponse:
        """Record a refund."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payments/{payment_id}/refunds"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentRefundResponse(**data)

    def void_deal_payment(
        self, deal_id: int, payment_id: int, body: PaymentVoidRequest
    ) -> PaymentResponse:
        """Record a payment as void."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payments/{payment_id}/void"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentResponse(**data)

    def decide_deal_payment_refund_service(
        self,
        deal_id: int,
        payment_id: int,
        refund_id: int,
        body: PaymentRefundServiceInput,
    ) -> PaymentRefundResponse:
        """Record what happens to the service after a refund."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payments/{payment_id}/refunds/{refund_id}/service"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentRefundResponse(**data)

    def get_payments(
        self,
        deal_id: int | None = None,
        paid_after: str | None = None,
        paid_before: str | None = None,
        status: str | None = None,
        voided: bool | None = None,
        source: str | None = None,
        external_id: str | None = None,
        limit: int = 10,
        offset: int = 0,
    ) -> PaymentListResponse:
        """List payments."""
        url = f"{self.base_url}/api/v3/payments"
        params = self.build_params(
            deal_id=deal_id,
            paid_after=paid_after,
            paid_before=paid_before,
            status=status,
            voided=voided,
            source=source,
            external_id=external_id,
            limit=limit,
            offset=offset,
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentListResponse(**data)

    def create_payment_fulfillment(
        self, payment_id: int, body: PaymentFulfillmentCreate
    ) -> PaymentResponse:
        """Record a payment as processed."""
        url = f"{self.base_url}/api/v3/payments/{payment_id}/fulfillments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return PaymentResponse(**data)

    def create_customer_portal_session(
        self, body: CustomerPortalSessionCreate
    ) -> CustomerPortalSessionResponse:
        """Create a customer payment page link."""
        url = f"{self.base_url}/api/v3/customer_portal_sessions"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return CustomerPortalSessionResponse(**data)

    # ==========================================
    # WEBHOOKS
    # ==========================================

    def get_webhook_event_types(self) -> WebhookEventTypeListResponse:
        """List webhook event types."""
        url = f"{self.base_url}/api/v3/webhook-event-types"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookEventTypeListResponse(**data)

    def get_webhooks(self) -> WebhookListResponse:
        """List webhooks."""
        url = f"{self.base_url}/api/v3/webhooks"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookListResponse(**data)

    def create_webhook(self, body: WebhookCreate) -> WebhookSecretResponse:
        """Create a webhook."""
        url = f"{self.base_url}/api/v3/webhooks"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookSecretResponse(**data)

    def get_webhook(self, webhook_id: str) -> WebhookResponse:
        """Get a webhook."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookResponse(**data)

    def update_webhook(self, webhook_id: str, body: WebhookUpdate) -> WebhookResponse:
        """Update a webhook."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookResponse(**data)

    def delete_webhook(self, webhook_id: str) -> None:
        """Delete a webhook."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}"
        response = self.session.delete(url)
        self.handle_response(response.status_code, self.load_json(response.text))

    def rotate_webhook_secret(self, webhook_id: str) -> WebhookSecretResponse:
        """Generate a new webhook signing secret."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}/rotate-secret"
        response = self.session.post(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookSecretResponse(**data)

    def send_webhook_test(self, webhook_id: str) -> WebhookDeliveryResponse:
        """Send a test event to a webhook."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}/test"
        response = self.session.post(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookDeliveryResponse(**data)

    def get_webhook_deliveries(
        self,
        webhook_id: str,
        limit: int = 10,
        offset: int = 0,
        status: str | None = None,
        type: str | None = None,
        from_: str | None = None,
        to: str | None = None,
    ) -> WebhookDeliveryListResponse:
        """List webhook deliveries."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}/deliveries"
        params = self.build_params(
            **{
                "limit": limit,
                "offset": offset,
                "status": status,
                "type": type,
                "from": from_,
                "to": to,
            }
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookDeliveryListResponse(**data)

    def get_webhook_delivery(
        self, webhook_id: str, delivery_id: int
    ) -> WebhookDeliveryResponse:
        """Get a webhook delivery."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}/deliveries/{delivery_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookDeliveryResponse(**data)

    def resend_webhook_delivery(
        self, webhook_id: str, delivery_id: int
    ) -> WebhookResendResponse:
        """Send a webhook delivery again."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}/deliveries/{delivery_id}/resend"
        response = self.session.post(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookResendResponse(**data)

    def resend_failed_webhook_deliveries(
        self, webhook_id: str, body: WebhookResendRangeRequest
    ) -> WebhookResendRangeResponse:
        """Send a webhook's failed deliveries again."""
        url = f"{self.base_url}/api/v3/webhooks/{webhook_id}/resend-failed"
        payload = body.model_dump(mode="json", by_alias=True, exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return WebhookResendRangeResponse(**data)

    # ==========================================
    # SALES: DEAL PAYMENT TERMS & LINE EARLY END
    # ==========================================

    def set_deal_automatic_actions(
        self, deal_id: int, body: DealAutomaticActionsUpdate
    ) -> DealPaymentTermsResponse:
        """Set a deal's automatic actions."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/automatic-actions"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealPaymentTermsResponse(**data)

    def set_deal_payment_terms(
        self, deal_id: int, body: DealPaymentTermsUpdate
    ) -> DealPaymentTermsResponse:
        """Set a deal's payment terms."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/payment-terms"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.put(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealPaymentTermsResponse(**data)

    def end_deal_line_early(
        self, deal_id: int, line_id: int, body: DealLineEndEarlyCreate
    ) -> DealResponse:
        """End a deal line early."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/line-items/{line_id}/end-early"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    def cancel_deal_line_early_end(
        self,
        deal_id: int,
        line_id: int,
        body: DealLineEndEarlyCancel | None = None,
    ) -> DealResponse:
        """Remove a deal line's early end."""
        url = f"{self.base_url}/api/v3/deals/{deal_id}/line-items/{line_id}/end-early/cancel"
        payload = body.model_dump(mode="json", exclude_unset=True) if body else {}
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return DealResponse(**data)

    # ==========================================
    # FEEDBACK (IDEAS & ANNOUNCEMENTS)
    # ==========================================

    def get_idea_announcements(
        self, limit: int = 20, offset: int = 0
    ) -> AnnouncementListResponse:
        """List feedback board announcements."""
        url = f"{self.base_url}/api/v3/idea-announcements"
        params = self.build_params(limit=limit, offset=offset)
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return AnnouncementListResponse(**data)

    def create_idea_announcement(
        self, body: AnnouncementCreate
    ) -> AnnouncementResponse:
        """Create a draft feedback board announcement."""
        url = f"{self.base_url}/api/v3/idea-announcements"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return AnnouncementResponse(**data)

    def publish_idea_announcement(
        self, announcement_id: int, body: IdeaPublishRequest
    ) -> AnnouncementResponse:
        """Publish a feedback board announcement."""
        url = f"{self.base_url}/api/v3/idea-announcements/{announcement_id}/publish"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return AnnouncementResponse(**data)

    def get_ideas(
        self,
        limit: int = 20,
        offset: int = 0,
        q: str | None = None,
        type: str | None = None,
        status: str | None = None,
        topic_id: int | None = None,
        sort: str | None = None,
    ) -> IdeaListResponse:
        """List feedback board ideas."""
        url = f"{self.base_url}/api/v3/ideas"
        params = self.build_params(
            limit=limit,
            offset=offset,
            q=q,
            type=type,
            status=status,
            topic_id=topic_id,
            sort=sort,
        )
        response = self.session.get(url, params=params)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaListResponse(**data)

    def create_idea(self, body: IdeaCreate) -> IdeaResponse:
        """Create a feedback board idea."""
        url = f"{self.base_url}/api/v3/ideas"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def get_idea(self, idea_id: int) -> IdeaResponse:
        """Get a feedback board idea."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}"
        response = self.session.get(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def update_idea(self, idea_id: int, body: IdeaUpdate) -> IdeaResponse:
        """Update a feedback board idea."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.patch(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def create_idea_comment(
        self, idea_id: int, body: IdeaCommentCreate
    ) -> IdeaCommentResponse:
        """Add a comment to an idea."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}/comments"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaCommentResponse(**data)

    def merge_idea(self, idea_id: int, body: IdeaMergeCreate) -> IdeaResponse:
        """Mark an idea as a duplicate and merge it into another idea."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}/merge"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def set_idea_status(self, idea_id: int, body: IdeaStatusUpdate) -> IdeaResponse:
        """Set an idea's status."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}/status"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def link_idea_ticket(
        self, idea_id: int, body: IdeaTicketLinkCreate
    ) -> IdeaResponse:
        """Add a ticket link to an idea."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}/tickets"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def unlink_idea_ticket(self, idea_id: int, ticket_id: int) -> IdeaResponse:
        """Remove a ticket link from an idea."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}/tickets/{ticket_id}"
        response = self.session.delete(url)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)

    def vote_idea(self, idea_id: int, body: IdeaVoteCreate) -> IdeaResponse:
        """Add a vote to an idea on behalf of a customer."""
        url = f"{self.base_url}/api/v3/ideas/{idea_id}/votes"
        payload = body.model_dump(mode="json", exclude_unset=True)
        response = self.session.post(url, json=payload)
        data = self.handle_response(response.status_code, self.load_json(response.text))
        return IdeaResponse(**data)
