from datetime import date as Date
from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class Meta(BaseModel):
    count: int
    limit: int
    offset: int


class Call(BaseModel):
    uuid: str
    started_at: str
    ended_at: str
    direction: str
    call_duration: int | None = None
    first_touch_duration: int | None = None
    missing_call: bool | None = None
    answered_at: str | None = None
    bridged_at: str | None = None
    deal_id: int | None = None
    has_recording: bool | None = None
    inserted_at: str | None = None
    record_url: str | None = None
    team_touch_at: str | None = None
    updated_at: str | None = None
    voicemail_url: str | None = None


class CallDetail(BaseModel):
    uuid: str
    started_at: datetime
    ended_at: datetime
    direction: str
    call_duration: int | None = None
    first_touch_duration: int | None = None
    missing_call: bool | None = None
    answered_at: datetime | None = None
    bridged_at: datetime | None = None
    caller_id: int | None = None
    contact_id: int | None = None
    credited: bool | None = None
    related_id: int | None = None
    related_type: str | None = None
    channel_type: str | None = None
    number_id: int | None = None
    caller_number: str | None = None
    voicemail_id: int | None = None
    voicemail_type: str | None = None
    hangup_by: str | None = None
    missing_call_reason: str | None = None
    caller_type: str | None = None
    callee_id: int | None = None
    voicemail_url: str | None = None
    channel_id: int | None = None
    user_id: int | None = None
    callee_number: str | None = None
    call_flow: list[dict[str, Any]] | list[Any] | str | None = None
    record_url: str | None = None
    callback_time: datetime | None = None
    callback_cdr_uuid: str | None = None
    callee_type: str | None = None
    callback_user_id: int | None = None
    deal_id: int | None = None
    has_recording: bool | None = None
    inserted_at: datetime | None = None
    team_touch_at: datetime | None = None
    updated_at: datetime | None = None


class CallListResponse(BaseModel):
    data: list[Call]
    meta: Meta


class CallDetailResponse(BaseModel):
    data: CallDetail


class CallAndBridge(BaseModel):
    id: str


class CallAndBridgeResponse(BaseModel):
    data: CallAndBridge


class Task(BaseModel):
    id: int
    name: str
    description: str | None = None
    done: bool
    done_at: datetime | None = None
    assign_to_user_id: int | None = None
    company_id: int | None = None
    contact_id: int | None = None
    deal_id: int | None = None
    companies: list[dict[str, Any]] | None = None
    contacts: list[dict[str, Any]] | None = None
    due_date: datetime | None = None
    priority: str | None = None


class TaskListResponse(BaseModel):
    data: list[Task]
    meta: Meta


class TaskCreate(BaseModel):
    name: str
    description: str | None = None
    assign_to_user_id: int | None = None
    auto_assign_to_user: bool | None = None
    company_id: int | None = None
    company_ids: list[int] | None = None
    contact_id: int | None = None
    contact_ids: list[int] | None = None
    deal_id: int | None = None
    deal_ids: list[int] | None = None
    due_date: datetime | None = None
    priority: str | None = None
    task_list_id: int | None = None


class TaskResponse(BaseModel):
    data: Task


class TaskDetail(BaseModel):
    id: int
    name: str
    description: str | None = None
    done: bool
    done_at: datetime | None = None
    assign_to_user_id: int | None = None
    auto_assign_to_user: bool | None = None
    company_id: int | None = None
    company_ids: list[int] | None = None
    contact_id: int | None = None
    contact_ids: list[int] | None = None
    deal_id: int | None = None
    deal_ids: list[int] | None = None
    companies: list[dict[str, Any]] | None = None
    contacts: list[dict[str, Any]] | None = None
    due_date: datetime | None = None
    priority: str | None = None
    task_list_id: int | None = None


class TaskDetailResponse(BaseModel):
    data: TaskDetail


class CountMeta(BaseModel):
    count: int


class UserSummary(BaseModel):
    id: int
    email: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    full_name: str | None = None


class NamedAttribute(BaseModel):
    id: int | None = None
    name: str | None = None


class Phone(BaseModel):
    number: str
    id: int | None = None
    country: str | None = None
    order: int | None = None


class PhoneInput(BaseModel):
    number: str
    country: str


class PhoneRequest(BaseModel):
    phones: list[PhoneInput]


class PhoneListResponse(BaseModel):
    data: list[Phone]
    meta: dict[str, Any] | None = None


class Email(BaseModel):
    email: str
    order: int | None = None


class EmailInput(BaseModel):
    email: str


class EmailRequest(BaseModel):
    emails: list[str]


class EmailListResponse(BaseModel):
    data: list[Email]
    meta: dict[str, Any] | None = None


class Tag(BaseModel):
    id: int
    name: str
    color: str
    color_name: str
    description: str | None = None


class TagResponse(BaseModel):
    data: Tag


class TagListResponse(BaseModel):
    data: list[Tag]
    meta: Meta | None = None


class TagCreate(BaseModel):
    tag_id: int


class Comment(BaseModel):
    id: int
    content: str
    user: UserSummary | None = None


class CommentResponse(BaseModel):
    data: Comment


class CommentListResponse(BaseModel):
    data: list[Comment]
    meta: Meta | None = None


class CommentCreate(BaseModel):
    content: str


class AssignRequest(BaseModel):
    assign_to_user_id: int | None = None


class CustomFieldDefinition(BaseModel):
    name: str
    slug: str
    field_type: str
    active: bool
    position: int
    required: bool
    number_type: str | None = None
    options: list[str] | None = None


class CustomFieldDefinitionListResponse(BaseModel):
    data: list[CustomFieldDefinition]
    meta: CountMeta | None = None


class EmployeeSizeOption(BaseModel):
    value: str
    label: str


class EmployeeSizeListResponse(BaseModel):
    data: list[EmployeeSizeOption]
    meta: CountMeta | None = None


class LifeCycle(BaseModel):
    id: int
    name: str
    order: int | None = None


class LifeCycleListResponse(BaseModel):
    data: list[LifeCycle]
    meta: Meta | None = None


class SectorListResponse(BaseModel):
    data: list[NamedAttribute]
    meta: Meta | None = None


class SourceListResponse(BaseModel):
    data: list[NamedAttribute]
    meta: Meta | None = None


class AttributeGroup(BaseModel):
    data: list[dict[str, Any]] = []
    count: int | None = None
    truncated: bool | None = None


class ContactCenterAttributes(BaseModel):
    employee_sizes: AttributeGroup | None = None
    life_cycles: AttributeGroup | None = None
    sectors: AttributeGroup | None = None
    sources: AttributeGroup | None = None


class ContactCenterAttributesResponse(BaseModel):
    data: ContactCenterAttributes


class Billing(BaseModel):
    address: str | None = None
    country: str | None = None
    legal_name: str | None = None
    postal_code: str | None = None
    tax_id: str | None = None
    tax_office: str | None = None


class ContactCompany(BaseModel):
    id: int | None = None
    name: str | None = None
    linkedin_url: str | None = None
    website_url: str | None = None


class Contact(BaseModel):
    id: int
    first_name: str | None = None
    last_name: str | None = None
    full_name: str | None = None
    job_title: str | None = None
    external_id: str | None = None
    custom_url: str | None = None
    linkedin_url: str | None = None
    customer_portal_access: bool | None = None
    billing: Billing | None = None
    emails: list[Email] | None = None
    phones: list[Phone] | None = None
    company: ContactCompany | None = None
    user: UserSummary | None = None
    life_cycle: NamedAttribute | None = None
    sector: NamedAttribute | None = None
    source: NamedAttribute | None = None
    custom_fields: dict[str, Any] | None = None


class ContactResponse(BaseModel):
    data: Contact


class ContactListResponse(BaseModel):
    data: list[Contact]
    meta: Meta


class ContactCreate(BaseModel):
    first_name: str
    last_name: str | None = None
    job_title: str | None = None
    company_id: int | None = None
    assign_to_user_id: int | None = None
    external_id: str | None = None
    custom_url: str | None = None
    linkedin_url: str | None = None
    life_cycle_id: int | None = None
    sector_id: int | None = None
    source_id: int | None = None
    custom_fields: dict[str, Any] | None = None
    phones: list[PhoneInput] | None = None
    emails: list[EmailInput] | None = None


class ContactUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    job_title: str | None = None
    company_id: int | None = None
    assign_to_user_id: int | None = None
    external_id: str | None = None
    custom_url: str | None = None
    linkedin_url: str | None = None
    life_cycle_id: int | None = None
    sector_id: int | None = None
    source_id: int | None = None
    custom_fields: dict[str, Any] | None = None


class ConsentEvidence(BaseModel):
    note: str


class Consent(BaseModel):
    id: int
    action: str
    purpose: str
    source: str | None = None
    performed_at: datetime | None = None
    expires_at: datetime | None = None
    evidence: dict[str, Any] | None = None
    text_version: str | None = None


class ConsentResponse(BaseModel):
    data: Consent


class ConsentListResponse(BaseModel):
    data: list[Consent]


class ConsentCreate(BaseModel):
    action: str
    evidence: ConsentEvidence
    expires_at: datetime | None = None


class CompanyContact(BaseModel):
    id: int
    first_name: str | None = None
    last_name: str | None = None
    full_name: str | None = None
    job_title: str | None = None


class Company(BaseModel):
    id: int
    name: str
    external_id: str | None = None
    custom_url: str | int | None = None
    linkedin_url: str | None = None
    website_url: str | None = None
    employee_size: str | None = None
    billing: Billing | None = None
    emails: list[Email] | None = None
    phones: list[Phone] | None = None
    contacts: list[CompanyContact] | None = None
    user: UserSummary | None = None
    life_cycle: NamedAttribute | None = None
    sector: NamedAttribute | None = None
    source: NamedAttribute | None = None
    custom_fields: dict[str, Any] | None = None


class CompanyResponse(BaseModel):
    data: Company


class CompanyListResponse(BaseModel):
    data: list[Company]
    meta: Meta


class CompanyCreate(BaseModel):
    name: str
    description: str | None = None
    assign_to_user_id: int | None = None
    external_id: str | None = None
    custom_url: str | None = None
    linkedin_url: str | None = None
    website_url: str | None = None
    employee_size: str | None = None
    life_cycle_id: int | None = None
    sector_id: int | None = None
    source_id: int | None = None
    custom_fields: dict[str, Any] | None = None
    phones: list[PhoneInput] | None = None
    emails: list[EmailInput] | None = None


class CompanyUpdate(BaseModel):
    name: str | None = None
    external_id: str | None = None
    custom_url: str | None = None
    linkedin_url: str | None = None
    website_url: str | None = None
    employee_size: str | None = None
    life_cycle_id: int | None = None
    sector_id: int | None = None
    source_id: int | None = None
    custom_fields: dict[str, Any] | None = None


class LookupData(BaseModel):
    contacts: list[Contact]
    companies: list[Company]


class LookupByEmailResponse(BaseModel):
    data: LookupData


class LookupByPhoneResponse(BaseModel):
    data: LookupData


class Inbox(BaseModel):
    id: str
    name: str
    description: str | None = None
    type: str | None = None
    user_case: str | None = None
    whatsapp_calls_enabled: bool | None = None


class InboxResponse(BaseModel):
    data: Inbox


class InboxListResponse(BaseModel):
    data: list[Inbox]
    meta: Meta | None = None


class InboxUpdate(BaseModel):
    whatsapp_calls_enabled: bool


class ConversationContactInfo(BaseModel):
    email: str | None = None
    name: str | None = None
    phone: str | None = None


class Conversation(BaseModel):
    id: str
    inbox_id: str
    status: str
    last_activity_at: datetime
    contact_id: int | None = None
    company_id: int | None = None
    assignee_id: int | None = None
    unread_count: int | None = None
    last_message_preview: str | None = None
    contact_info: ConversationContactInfo | None = None
    answered_at: datetime | None = None
    bridged_at: datetime | None = None
    closed_at: datetime | None = None


class ConversationResponse(BaseModel):
    data: Conversation


class ConversationListResponse(BaseModel):
    data: list[Conversation]
    meta: Meta


class ConversationUpdate(BaseModel):
    assignee_id: int | None = None
    contact_id: int | None = None
    company_id: int | None = None
    status: str | None = None


class Message(BaseModel):
    id: str | None = None
    conversation_id: str | None = None
    type: str | None = None
    direction: str | None = None
    author: str | None = None
    user_id: int | None = None
    state: str | None = None
    payload: dict[str, Any] | None = None
    media_url: str | None = None
    error_code: int | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class MessageResponse(BaseModel):
    data: Message


class MessageListResponse(BaseModel):
    data: list[Message]
    meta: Meta


class TextMessageCreate(BaseModel):
    text: str


class TemplateHeaderMedia(BaseModel):
    url: str
    filename: str | None = None


class TemplateMessageCreate(BaseModel):
    element_name: str
    language_code: str
    to: str
    conversation_id: str | None = None
    header_media: TemplateHeaderMedia | None = None
    opens_conversation: bool | None = None
    variables: dict[str, str] | None = None


class TemplateMessage(BaseModel):
    id: str
    element_name: str
    language_code: str
    to: str
    state: str
    gsm_id: str | None = None
    category: str | None = None
    inserted_at: datetime | None = None
    contact_id: int | None = None
    company_id: int | None = None
    conversation_id: str | None = None
    message_id: str | None = None


class TemplateMessageResponse(BaseModel):
    data: TemplateMessage


class CardRow(BaseModel):
    type: str | None = None
    text: str | None = None
    label: str | None = None
    link: str | None = None
    user_id: int | None = None
    android: str | None = None
    ios: str | None = None


class CardCreate(BaseModel):
    card: list[CardRow]


class Card(BaseModel):
    call_id: Any | None = None
    card: list[CardRow] = []


class CardResponse(BaseModel):
    data: Card


class CardListResponse(BaseModel):
    data: list[list[CardRow]]


class Disposition(BaseModel):
    id: int
    name: str
    code: str
    outcome: str
    direction: str
    order: int
    active: bool
    description: str | None = None
    team_ids: list[int] | None = None


class DispositionListResponse(BaseModel):
    data: list[Disposition]
    meta: CountMeta | None = None


class DispositionActor(BaseModel):
    user_id: int
    at: datetime | None = None
    name: str | None = None


class DispositionOnCall(BaseModel):
    editable: bool
    edit_window_minutes: int
    disposition_id: int | None = None
    code: str | None = None
    name: str | None = None
    direction: str | None = None
    outcome: str | None = None
    editable_until: datetime | None = None
    set_by: DispositionActor | None = None
    updated_by: DispositionActor | None = None
    ai_suggestion: dict[str, Any] | None = None


class DispositionOnCallResponse(BaseModel):
    data: DispositionOnCall


class DispositionUpdate(BaseModel):
    disposition_id: int | None = None
    disposition_code: str | None = None


class Extension(BaseModel):
    name: str
    number: int | str
    target_id: int
    target_type: str


class ExtensionResponse(BaseModel):
    data: Extension


class ExtensionListResponse(BaseModel):
    data: list[Extension]
    meta: Meta | None = None


class ExtensionCallCreate(BaseModel):
    number_id: int
    callee_number: str
    wait_for_answer: bool | None = None


class ExtensionCall(BaseModel):
    id: str


class Greeting(BaseModel):
    id: int
    name: str
    state: str
    direct_dial_extension: bool | None = None
    input_timeout: int | None = None
    max_input_try_count: int | None = None


class GreetingResponse(BaseModel):
    data: Greeting


class GreetingListResponse(BaseModel):
    data: list[Greeting]
    meta: Meta | None = None


class Number(BaseModel):
    id: int
    name: str
    number: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class NumberResponse(BaseModel):
    data: Number


class NumberListResponse(BaseModel):
    data: list[Number]
    meta: Meta | None = None


class Team(BaseModel):
    id: int
    name: str
    state: str
    strategy: str
    user_case: str | bool
    callback_action: str
    callback: bool | None = None
    callback_dtmf: int | None = None
    locale: str | None = None
    play_announcement: bool | None = None
    say_line_number: bool | None = None
    say_line_number_in_second: int | None = None
    wrap_up_time: int | None = None


class TeamResponse(BaseModel):
    data: Team


class TeamListResponse(BaseModel):
    data: list[Team]
    meta: Meta | None = None


class Voicemail(BaseModel):
    id: int
    name: str


class VoicemailResponse(BaseModel):
    data: Voicemail


class VoicemailListResponse(BaseModel):
    data: list[Voicemail]
    meta: Meta | None = None


class ProcedureCategory(BaseModel):
    id: int | None = None
    name: str | None = None
    slug: str | None = None


class ProcedureVersion(BaseModel):
    number: int | None = None
    published_at: datetime | None = None


class ProcedureStepOption(BaseModel):
    id: int | None = None
    uuid: str | None = None
    label: str | None = None
    order: int | None = None
    terminates: bool | None = None


class ProcedureStepCondition(BaseModel):
    decision_step_id: int | None = None
    option_id: int | None = None


class ProcedureStep(BaseModel):
    uuid: str | None = None
    title: str | None = None
    body: str | None = None
    step_type: str | None = None
    decision_kind: str | None = None
    order: int | None = None
    options: list[ProcedureStepOption] = []
    conditions: list[ProcedureStepCondition] = []
    related_article: dict[str, Any] | None = None


class ProcedureSummary(BaseModel):
    uuid: str
    name: str
    slug: str | None = None
    status: str | None = None
    description: str | None = None
    category: ProcedureCategory | None = None


class ProcedureDetail(ProcedureSummary):
    body: str | None = None
    version: ProcedureVersion | None = None
    steps: list[ProcedureStep] = []


class ProcedureListResponse(BaseModel):
    data: list[ProcedureSummary]


class ProcedureResponse(BaseModel):
    data: ProcedureDetail


class DealLineItemInstallment(BaseModel):
    on: Date
    amount: float


class DealLineItem(BaseModel):
    id: int
    name: str
    quantity: float
    unit_price: float
    total: float
    billing_frequency: str
    billing_cycles: int | None = None
    code: str | None = None
    commissionable: bool | None = None
    communications_tax_rate: float | None = None
    discount_type: str | None = None
    discount_value: float | None = None
    ended_early_on: Date | None = None
    ended_early_reason: str | None = None
    ends_on: Date | None = None
    excise_duty_type: str | None = None
    excise_duty_value: float | None = None
    installments: list[DealLineItemInstallment] | None = None
    position: int | None = None
    product: dict[str, Any] | None = None
    product_id: int | None = None
    starts_on: Date | None = None
    unit: str | None = None
    unit_code: str | None = None
    vat_rate: float | None = None
    vat_withholding_rate: float | None = None


class DealAutoPayCard(BaseModel):
    brand: str | None = None
    last4: str | None = None


class DealAutoPay(BaseModel):
    card: DealAutoPayCard | None = None
    disabled_at: datetime | None = None
    disabled_source: str | None = None
    enabled: bool | None = None
    enabled_at: datetime | None = None
    source: str | None = None


class DealAutomaticActions(BaseModel):
    enabled: bool
    follows_deal_id: int | None = None
    off_since: datetime | None = None
    reason: str | None = None


class DealPaymentTermsLastDay(BaseModel):
    mode: str
    day: int | None = None
    days: int | None = None


class DealPaymentTermsRequestRule(BaseModel):
    mode: str
    days: int


class DealPaymentTerms(BaseModel):
    last_day: DealPaymentTermsLastDay | None = None
    request: DealPaymentTermsRequestRule | None = None


class DealCollectionNextAction(BaseModel):
    on: Date | None = None
    type: str | None = None


class DealCollection(BaseModel):
    automatic_actions: bool | None = None
    currency: str | None = None
    next_action: DealCollectionNextAction | None = None
    next_due_on: Date | None = None
    overdue_amount: float | None = None
    pause_ends_on: Date | None = None
    paused_on: Date | None = None
    status: str | None = None


class PaymentDifferenceSource(BaseModel):
    id: int
    origin_deal_id: int | None = None
    line_item_id: int | None = None
    line_name: str | None = None
    billing_frequency: str | None = None
    days: int | None = None
    period_days: int | None = None
    period_start: Date | None = None
    period_end: Date | None = None
    old_amount: float | None = None
    new_amount: float | None = None
    quantity_before: float | None = None
    quantity_after: float | None = None
    reason: str | None = None
    source_due_id: int | None = None


class DealCredit(BaseModel):
    id: int
    amount: float
    currency: str
    origin_deal_id: int | None = None
    remaining_amount: float | None = None
    difference: PaymentDifferenceSource | None = None


class PendingDifference(PaymentDifferenceSource):
    amount: float | None = None
    currency: str | None = None
    remaining_amount: float | None = None
    created_at: datetime | None = None


class PaymentFulfillment(BaseModel):
    id: int
    description: str
    created_at: datetime | None = None
    updated_at: datetime | None = None


class PaymentFulfillmentCreate(BaseModel):
    description: str


PaymentFulfillmentRequest = PaymentFulfillmentCreate


class PaymentDueItem(BaseModel):
    name: str
    quantity: float
    unit_price: float
    billing_frequency: str
    amount: float
    tax_amount: float
    amount_with_taxes: float
    vat_withholding_amount: float
    payable_amount: float
    code: str | None = None
    communications_tax_rate: float | None = None
    credit_id: int | None = None
    deal_line_item_id: int | None = None
    difference: PaymentDifferenceSource | None = None
    discount_type: str | None = None
    discount_value: float | None = None
    excise_duty_type: str | None = None
    excise_duty_value: float | None = None
    installment: dict[str, int] | None = None
    kind: str | None = None
    period_start: Date | None = None
    period_end: Date | None = None
    position: int | None = None
    product: dict[str, Any] | None = None
    prorated: bool | None = None
    unit: str | None = None
    unit_code: str | None = None
    vat_rate: float | None = None
    vat_withholding_rate: float | None = None


class PaymentDue(BaseModel):
    id: int
    due_on: Date
    period_start: Date
    period_end: Date
    amount: float
    tax_amount: float
    amount_with_taxes: float
    vat_withholding_amount: float
    payable_amount: float
    remaining_amount: float
    currency: str
    status: str
    paid_at: datetime | None = None
    fulfillments: list[PaymentFulfillment] = []
    items: list[PaymentDueItem] = []
    before_start: bool | None = None
    edit_reason: str | None = None
    edited_from_due_on: Date | None = None
    edited_from_payable_amount: float | None = None
    external_id: str | None = None
    issued_on: Date | None = None
    kind: str | None = None
    locked: bool | None = None
    locked_at: datetime | None = None
    paid_amount: float | None = None
    prior_settlement: str | None = None
    refund_closed_amount: float | None = None
    write_off_reason: str | None = None
    write_off_source: str | None = None
    written_off_amount: float | None = None
    written_off_at: datetime | None = None


class Deal(BaseModel):
    id: int
    name: str
    amount: float | None = None
    arr: float | None = None
    mrr: float | None = None
    currency: str | None = None
    state: str | None = None
    won_at: datetime | str | None = None
    lost_at: datetime | str | None = None
    assigned_user: dict[str, Any] | None = None
    churn_reason: dict[str, Any] | None = None
    company: dict[str, Any] | None = None
    company_id: int | None = None
    company_ids: list[int] | None = None
    contact: dict[str, Any] | None = None
    contact_id: int | None = None
    contact_ids: list[int] | None = None
    created_at: datetime | str | None = None
    custom_fields: dict[str, Any] | None = None
    end_cause: str | None = None
    end_kind: str | None = None
    end_source_deal: dict[str, Any] | None = None
    end_source_deal_id: int | None = None
    ended_by_user: dict[str, Any] | None = None
    ended_on: Date | None = None
    excluded_from_partner: bool | None = None
    expected_close_on: Date | None = None
    external_id: str | None = None
    kind: str | None = None
    lost_reason: dict[str, Any] | None = None
    partner: dict[str, Any] | None = None
    partner_id: int | None = None
    pipeline: dict[str, Any] | None = None
    pipeline_id: int | None = None
    previous_deal: dict[str, Any] | None = None
    previous_deal_id: int | None = None
    quote_payment_enabled: bool | None = None
    sdr_user: dict[str, Any] | None = None
    service_starts_on: Date | None = None
    shared_with_partner: bool | None = None
    stage: dict[str, Any] | None = None
    stage_id: int | None = None
    updated_at: datetime | str | None = None


class DealDetail(Deal):
    amount_source: str | None = None
    auto_pay: DealAutoPay | None = None
    automatic_actions: DealAutomaticActions | None = None
    collection: DealCollection | None = None
    credits: list[DealCredit] | None = None
    line_items: list[DealLineItem] | None = None
    line_items_version: str | None = None
    open_payment_dues: list[PaymentDue] | None = None
    payment_terms: DealPaymentTerms | None = None
    pending_differences: list[PendingDifference] | None = None


class DealResponse(BaseModel):
    data: DealDetail


class DealListResponse(BaseModel):
    data: list[Deal]
    meta: Meta


class User(BaseModel):
    id: int
    email: str
    first_name: str | None = None
    last_name: str | None = None
    full_name: str | None = None
    title: str | None = None
    avatar_url: str | None = None
    locale: str | None = None
    timezone: str | None = None
    owner: bool | None = None
    suspended: bool | None = None
    state: str | None = None
    state_changed_at: datetime | None = None
    phone_prefix: str | None = None
    phone_countries: Any | None = None
    default_number: dict[str, Any] | None = None
    signature: str | None = None
    voicemail: bool | None = None
    voicemail_action: str | None = None
    redirect: str | None = None
    redirect_to: str | None = None
    redirect_number: str | None = None
    teams: list[dict[str, Any]] | None = None


class UserResponse(BaseModel):
    data: User


class UserListResponse(BaseModel):
    data: list[User]
    meta: Meta


class UserUpdate(BaseModel):
    default_number: int | None = None
    state: str | None = None


class DirectionStats(BaseModel):
    count: int
    total_duration: int
    avg_duration: int


class CallStats(BaseModel):
    inbound: DirectionStats
    outbound: DirectionStats


class StateDurations(BaseModel):
    time_to_available: int
    time_to_away: int
    time_to_break: int
    time_to_busy: int
    time_to_remain: int
    time_to_unknown: int


class TodayStats(BaseModel):
    user_id: int
    date: Date
    timezone: str
    calls: CallStats
    states: StateDurations


class TodayStatsResponse(BaseModel):
    data: TodayStats


class ProfileData(BaseModel):
    user: dict[str, Any]
    account: dict[str, Any]
    capabilities: dict[str, Any]
    permissions: list[str]
    roles: list[dict[str, Any]]
    subscription: dict[str, Any] | None = None


class ProfileResponse(BaseModel):
    data: ProfileData


class MobileDeviceCreate(BaseModel):
    device_id: str
    fcm_token: str
    platform: str
    app_version: str
    os_version: str
    apns_token: str | None = None


class MobileDevice(BaseModel):
    device_id: str
    devices_count: int
    do_not_disturb: bool
    registered_at: int
    updated_at: int
    user_id: int
    apns_token: str | None = None
    app_version: str | None = None
    fcm_token: str | None = None
    os_version: str | None = None
    platform: str | None = None


class MobileDeviceUpdate(BaseModel):
    do_not_disturb: bool


class MobileDeviceUpdateResponse(BaseModel):
    device_id: str
    do_not_disturb: bool
    updated_at: int


class MobileDeviceDeleteResponse(BaseModel):
    deleted: bool
    device_id: str
    devices_count: int


class PushTokenCreate(BaseModel):
    token: str
    token_type: str


class PushTokenResponse(BaseModel):
    user_id: int
    token_type: str
    last_seen: int


class SipTokenCreate(BaseModel):
    user_id: int | None = None


class SipTokenResponse(BaseModel):
    user_id: int
    sip_token: str
    sip_username: str
    sip_realm: str
    wss_url: str
    expires_at: int


class AttributionSource(BaseModel):
    url: str
    campaign: str | None = None
    campaignId: str | None = None
    dclid: str | None = None
    fbEventId: str | None = None
    fbc: str | None = None
    fbclid: str | None = None
    fbp: str | None = None
    gbraid: str | None = None
    gclid: str | None = None
    ip: str | None = None
    medium: str | None = None
    mediumId: str | None = None
    msclkid: str | None = None
    occurredAt: datetime | None = None
    referrer: str | None = None
    userAgent: str | None = None
    utmContent: str | None = None
    utmMedium: str | None = None
    utmSource: str | None = None
    wbraid: str | None = None


class AttributionCreate(BaseModel):
    source: AttributionSource
    consent: bool
    companyId: int | None = None
    contactId: int | None = None
    device: str | None = None
    visitorId: str | None = None


class AttributionResponse(BaseModel):
    eventId: int
    linkedEvents: int
    companyId: int | None = None
    contactId: int | None = None


class TaskUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    done: bool | None = None
    assign_to_user_id: int | None = None
    company_id: int | None = None
    company_ids: list[int] | None = None
    contact_id: int | None = None
    contact_ids: list[int] | None = None
    deal_id: int | None = None
    deal_ids: list[int] | None = None
    due_date: datetime | None = None
    priority: str | None = None
    task_list_id: int | None = None


# ==========================================
# NEW MODELS (API v3 Expansion)
# ==========================================


class LookupLinkedinNormalized(BaseModel):
    url: str
    handle: str


class LookupLinkedinData(BaseModel):
    normalized: LookupLinkedinNormalized
    contacts: list[Contact]
    companies: list[Company]


class LookupByLinkedinResponse(BaseModel):
    data: LookupLinkedinData


class LookupWebsiteCompany(Company):
    match: str | None = None


class LookupWebsiteNormalized(BaseModel):
    url: str
    host: str
    domain: str


class LookupWebsiteData(BaseModel):
    normalized: LookupWebsiteNormalized
    contacts: list[Contact]
    companies: list[LookupWebsiteCompany]


class LookupByWebsiteResponse(BaseModel):
    data: LookupWebsiteData


class Activity(BaseModel):
    id: int
    type: str
    version: int | None = None
    group: str | None = None
    occurred_at: datetime | None = None
    recorded_at: datetime | None = None
    actor: dict[str, Any] | None = None
    company: dict[str, Any] | None = None
    contact: dict[str, Any] | None = None
    deal: dict[str, Any] | None = None
    ticket: dict[str, Any] | None = None
    source: dict[str, Any] | None = None
    content: str | None = None
    deep_link: str | None = None
    detail: str | None = None
    edited: bool | None = None
    names: dict[str, Any] | None = None
    payload: dict[str, Any] | None = None


class ActivityResponse(BaseModel):
    data: Activity


class ActivityListMeta(BaseModel):
    limit: int
    next_cursor: str | None = None


class ActivityListResponse(BaseModel):
    data: list[Activity]
    meta: ActivityListMeta | None = None


class ActivityCompanyTarget(BaseModel):
    id: int | None = None
    external_id: str | None = None


class ActivityContactTarget(BaseModel):
    id: int | None = None
    external_id: str | None = None
    email: str | None = None
    phone: str | None = None


class ActivityCreate(BaseModel):
    type: str
    occurred_at: datetime
    external_key: str
    company: ActivityCompanyTarget | dict[str, Any] | None = None
    contact: ActivityContactTarget | dict[str, Any] | None = None
    deal_id: int | None = None
    payload: dict[str, Any] | None = None
    version: int | None = None


ActivityCreateRequest = ActivityCreate


class ActivityTypeField(BaseModel):
    name: str
    type: str
    required: bool | None = None
    format: str | None = None
    max_length: int | None = None
    minimum: int | None = None
    values: list[str] | None = None


class ActivityType(BaseModel):
    type: str
    label: str | None = None
    group: str | None = None
    group_label: str | None = None
    version: int | None = None
    enabled: bool | None = None
    writable: bool | None = None
    fields: list[ActivityTypeField] | None = None


class ActivityTypeListResponse(BaseModel):
    data: list[ActivityType]


class ActivityLastSeen(BaseModel):
    last_seen_at: datetime | None = None
    unseen_count: int | None = None
    unseen_count_capped: bool | None = None


class ActivityLastSeenResponse(BaseModel):
    data: ActivityLastSeen


class ActivityLastSeenUpdate(BaseModel):
    last_seen_at: datetime


ActivityLastSeenRequest = ActivityLastSeenUpdate


class AppInstallationIgnoredKey(BaseModel):
    key: str
    reason: str


class AppInstallationSettingsUpdate(BaseModel):
    app: str
    platform: str
    captured_at: datetime
    settings: dict[str, Any]
    app_version: str | None = None
    build_number: str | None = None
    device_model: str | None = None
    os_version: str | None = None


AppInstallationSettingsRequest = AppInstallationSettingsUpdate


class AppInstallationSettingsResponse(BaseModel):
    applied: bool
    changed_keys: list[str]
    ignored_keys: list[AppInstallationIgnoredKey]


class KnowledgeBase(BaseModel):
    id: int
    name: str
    access: str | None = None
    approval_required: bool | None = None
    article_count: int | None = None
    document_control: bool | None = None
    four_eyes_required: bool | None = None
    locale: str | None = None
    revision_tracked: bool | None = None


class KnowledgeBaseResponse(BaseModel):
    data: KnowledgeBase


class KnowledgeBaseListResponse(BaseModel):
    data: list[KnowledgeBase]


class KnowledgeBaseCategory(BaseModel):
    id: int
    name: str
    content_id: int | None = None
    description: str | None = None
    icon: str | None = None
    order: int | None = None
    updated_at: datetime | None = None


class KnowledgeBaseCategoryResponse(BaseModel):
    data: KnowledgeBaseCategory


class KnowledgeBaseCategoryListResponse(BaseModel):
    data: list[KnowledgeBaseCategory]


class KnowledgeBaseCategoryCreate(BaseModel):
    name: str
    description: str
    icon: str | None = None
    meta_description: str | None = None
    meta_title: str | None = None


KnowledgeBaseCategoryCreateRequest = KnowledgeBaseCategoryCreate


class KnowledgeBaseCategoryUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    icon: str | None = None
    meta_description: str | None = None
    meta_title: str | None = None


KnowledgeBaseCategoryUpdateRequest = KnowledgeBaseCategoryUpdate


class KnowledgeBaseOrderUpdate(BaseModel):
    ids: list[int]


KnowledgeBaseOrderRequest = KnowledgeBaseOrderUpdate


class KnowledgeBaseOrderResponse(BaseModel):
    data: list[int]


class KnowledgeBaseArticleDocument(BaseModel):
    code: str | None = None
    owner_user_id: int | None = None
    review_due_on: Date | None = None
    review_status: str | None = None
    type_id: int | None = None


class KnowledgeBaseUnresolvedReference(BaseModel):
    id: str
    scheme: str


class KnowledgeBaseArticle(BaseModel):
    id: int
    name: str
    content_id: int | None = None
    category_id: int | None = None
    uuid: str | None = None
    slug: str | None = None
    status: str | None = None
    mode: str | None = None
    description: str | None = None
    body: str | None = None
    external_key: str | None = None
    has_working_copy: bool | None = None
    in_review: bool | None = None
    meta_description: str | None = None
    meta_title: str | None = None
    url: str | None = None
    document: KnowledgeBaseArticleDocument | None = None
    unresolved_references: list[KnowledgeBaseUnresolvedReference] | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class KnowledgeBaseArticleResponse(BaseModel):
    data: KnowledgeBaseArticle


class KnowledgeBasePageMeta(BaseModel):
    limit: int
    offset: int
    total: int | None = None
    count: int | None = None


class KnowledgeBaseArticleListResponse(BaseModel):
    data: list[KnowledgeBaseArticle]
    meta: KnowledgeBasePageMeta | None = None


class KnowledgeBaseArticleCreate(BaseModel):
    category_id: int
    name: str
    description: str
    body: str | None = None
    document_code: str | None = None
    document_type_id: int | None = None
    external_key: str | None = None
    meta_description: str | None = None
    meta_title: str | None = None
    owner_user_id: int | None = None


KnowledgeBaseArticleCreateRequest = KnowledgeBaseArticleCreate


class KnowledgeBaseArticleUpdate(BaseModel):
    category_id: int | None = None
    name: str | None = None
    description: str | None = None
    body: str | None = None
    document_code: str | None = None
    document_type_id: int | None = None
    external_key: str | None = None
    meta_description: str | None = None
    meta_title: str | None = None
    owner_user_id: int | None = None


KnowledgeBaseArticleUpdateRequest = KnowledgeBaseArticleUpdate


class KnowledgeBaseArticleUpsert(BaseModel):
    category_id: int | None = None
    name: str | None = None
    description: str | None = None
    body: str | None = None
    document_code: str | None = None
    document_type_id: int | None = None
    meta_description: str | None = None
    meta_title: str | None = None
    owner_user_id: int | None = None


KnowledgeBaseArticleUpsertRequest = KnowledgeBaseArticleUpsert


class KnowledgeBaseArticlePublish(BaseModel):
    change_note: str | None = None


KnowledgeBaseArticlePublishRequest = KnowledgeBaseArticlePublish


class KnowledgeBaseArticleSubmit(BaseModel):
    change_note: str


KnowledgeBaseArticleSubmitRequest = KnowledgeBaseArticleSubmit


class KnowledgeBaseReviewRequest(BaseModel):
    id: int | None = None
    article_id: int | None = None
    proposed_number: int | None = None
    status: str | None = None


class KnowledgeBaseReviewRequestResponse(BaseModel):
    data: KnowledgeBaseReviewRequest


class KnowledgeBaseTextMatchInput(BaseModel):
    text: str
    context: list[str] | None = None


class KnowledgeBaseTextMatchCreate(BaseModel):
    texts: list[KnowledgeBaseTextMatchInput]
    limit: int | None = None


KnowledgeBaseTextMatchRequest = KnowledgeBaseTextMatchCreate


class KnowledgeBaseTextMatchLine(BaseModel):
    line: int
    text: str


class KnowledgeBaseTextMatchArticle(BaseModel):
    id: int
    name: str
    external_key: str | None = None
    has_working_copy: bool | None = None
    lines: list[KnowledgeBaseTextMatchLine] = []
    url: str | None = None
    why: str | None = None


class KnowledgeBaseTextMatchResult(BaseModel):
    text: str
    total: int
    rule: str | None = None
    skipped: str | None = None
    articles: list[KnowledgeBaseTextMatchArticle] = []


class KnowledgeBaseTextMatchResponse(BaseModel):
    data: list[KnowledgeBaseTextMatchResult]


class KnowledgeBaseWorkingCopy(BaseModel):
    article_id: int
    name: str
    description: str | None = None
    body: str | None = None
    unresolved_references: list[KnowledgeBaseUnresolvedReference] = []
    updated_at: datetime | None = None


class KnowledgeBaseWorkingCopyResponse(BaseModel):
    data: KnowledgeBaseWorkingCopy | None = None


class KnowledgeBaseWorkingCopyUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    body: str | None = None


KnowledgeBaseWorkingCopyRequest = KnowledgeBaseWorkingCopyUpdate


class Media(BaseModel):
    uuid: str
    name: str
    description: str | None = None
    private: bool | None = None
    reference: str | None = None
    size: int | None = None
    type: str | None = None
    url: str | None = None
    created_at: datetime | None = None


class MediaResponse(BaseModel):
    data: Media


class MediaListResponse(BaseModel):
    data: list[Media]
    meta: KnowledgeBasePageMeta | None = None


class MediaCreate(BaseModel):
    name: str
    content_base64: str
    content_id: int | None = None
    description: str | None = None
    filename: str | None = None
    private: bool | None = None


MediaCreateRequest = MediaCreate


class MediaUsage(BaseModel):
    where: str
    name: str | None = None
    announcement_id: int | None = None
    article_id: int | None = None
    content_id: int | None = None
    course_id: int | None = None
    current: bool | None = None
    lesson_id: int | None = None
    procedure_id: int | None = None
    revision: int | None = None
    version: int | None = None


class MediaUsagesResponse(BaseModel):
    data: list[MediaUsage]


class Brand(BaseModel):
    id: int
    name: str
    is_default: bool
    inserted_at: datetime
    updated_at: datetime
    billing_address: str | None = None
    contact_address: str | None = None
    contact_email: str | None = None
    contact_phone: str | None = None
    contact_website: str | None = None
    favicon_url: str | None = None
    legal_name: str | None = None
    logo_dark_url: str | None = None
    logo_url: str | None = None
    primary_color: str | None = None
    social_facebook_url: str | None = None
    social_instagram_url: str | None = None
    social_linkedin_url: str | None = None
    social_x_url: str | None = None
    social_youtube_url: str | None = None
    tax_number: str | None = None


class BrandResponse(BaseModel):
    data: Brand


class BrandListResponse(BaseModel):
    data: list[Brand]


class AnnouncementCallTts(BaseModel):
    text: str
    language: str


class AnnouncementCallCreate(BaseModel):
    number_id: int
    callee_number: str
    audio_url: str | None = None
    greeting_id: int | None = None
    tts: AnnouncementCallTts | None = None
    pause_ms: int | None = None
    repeat: int | None = None
    wait_for_answer: bool | None = None


AnnouncementCallRequest = AnnouncementCallCreate


class AnnouncementCall(BaseModel):
    id: str


class AnnouncementCallResponse(BaseModel):
    data: AnnouncementCall


class DealRef(BaseModel):
    id: int
    name: str
    pipeline: dict[str, Any]
    stage: dict[str, Any]
    state: str


class CallDeal(BaseModel):
    deal: DealRef | None = None
    link: str | None = None
    linked_by_user_id: int | None = None
    linked_at: datetime | None = None
    options: list[DealRef] = []
    excluded_deal_ids: list[int] = []


class CallDealResponse(BaseModel):
    data: CallDeal


class CallDealUpdate(BaseModel):
    deal_id: int | None = None
    none: bool | None = None


CallDealUpdateRequest = CallDealUpdate


class NumberOfferingDocument(BaseModel):
    doc_type: str
    name: str
    value_kind: str
    value_kind_name: str | None = None
    address_scope: str | None = None
    address_scope_name: str | None = None
    max_age_days: int | None = None


class NumberOffering(BaseModel):
    id: str
    country: str
    country_name: str | None = None
    calling_code: str | None = None
    number_type: str
    number_type_name: str | None = None
    locality_matters: bool | None = None
    buy_url: str | None = None
    billing: dict[str, Any] | None = None
    documents: dict[str, list[NumberOfferingDocument]] | None = None
    price: dict[str, int] | None = None


class NumberOfferingMeta(BaseModel):
    call_prices_url: str | None = None
    generated_at: datetime | None = None
    jeton_per_currency_unit: dict[str, int] | None = None
    locale: str | None = None
    price_unit: str | None = None
    schema_version: int | None = None


class NumberOfferingListResponse(BaseModel):
    data: list[NumberOffering]
    meta: NumberOfferingMeta | None = None


class SipConnectionNumber(BaseModel):
    id: int
    number: str
    country: str | None = None


class SipConnection(BaseModel):
    id: int
    name: str
    username: str
    extension_number: str | None = None
    number_id: int | None = None
    number: SipConnectionNumber | None = None
    realm: str | None = None
    termination_uri: str | None = None
    termination_auth_enabled: bool | None = None
    termination_auth_username: str | None = None
    created_by_user_id: int | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class SipConnectionResponse(BaseModel):
    data: SipConnection


class SipConnectionListResponse(BaseModel):
    data: list[SipConnection]
    meta: Meta | None = None


class SipConnectionWithPassword(SipConnection):
    password: str | None = None


class SipConnectionWithPasswordResponse(BaseModel):
    data: SipConnectionWithPassword


class SipConnectionCreate(BaseModel):
    name: str
    username: str
    extension_number: str
    number_id: int
    password: str | None = None
    termination_uri: str | None = None
    termination_auth_enabled: bool | None = None
    termination_auth_username: str | None = None
    termination_auth_password: str | None = None


SipConnectionCreateRequest = SipConnectionCreate


class SipConnectionUpdate(BaseModel):
    name: str | None = None
    username: str | None = None
    extension_number: str | None = None
    number_id: int | None = None
    password: str | None = None
    termination_uri: str | None = None
    termination_auth_enabled: bool | None = None
    termination_auth_username: str | None = None
    termination_auth_password: str | None = None


SipConnectionUpdateRequest = SipConnectionUpdate


class SpeedDial(BaseModel):
    id: str
    name: str
    extension_number: str | None = None
    state: str | None = None
    web_service_url: str | None = None
    web_service_auth: bool | None = None
    web_service_username: str | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class SpeedDialResponse(BaseModel):
    data: SpeedDial


class SpeedDialListResponse(BaseModel):
    data: list[SpeedDial]
    meta: Meta | None = None


class SpeedDialCreate(BaseModel):
    name: str
    extension_number: str
    web_service_url: str
    state: str | None = None
    web_service_auth: bool | None = None
    web_service_username: str | None = None
    web_service_password: str | None = None


SpeedDialCreateRequest = SpeedDialCreate


class SpeedDialUpdate(BaseModel):
    name: str | None = None
    extension_number: str | None = None
    web_service_url: str | None = None
    state: str | None = None
    web_service_auth: bool | None = None
    web_service_username: str | None = None
    web_service_password: str | None = None


SpeedDialUpdateRequest = SpeedDialUpdate


class PipelineReason(BaseModel):
    id: int
    name: str


class PipelineStage(BaseModel):
    id: int
    name: str
    order: int | None = None


class Pipeline(BaseModel):
    id: int
    name: str
    brand_id: int | None = None
    churn_reason_required: bool | None = None
    churn_reasons: list[PipelineReason] = []
    lost_reasons: list[PipelineReason] = []
    stages: list[PipelineStage] = []


class PipelineListResponse(BaseModel):
    data: list[Pipeline]


class ProductCategory(BaseModel):
    id: int
    name: str
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class ProductCategoryListResponse(BaseModel):
    data: list[ProductCategory]
    meta: Meta | None = None


class ProductPrice(BaseModel):
    currency: str
    unit_price: float


class Product(BaseModel):
    id: int
    name: str
    billing_frequency: str
    prices: list[ProductPrice] = []
    active: bool
    category: dict[str, Any] | None = None
    code: str | None = None
    commissionable: bool | None = None
    communications_tax_rate: float | None = None
    description: str | None = None
    excise_duty_type: str | None = None
    excise_duty_value: float | None = None
    external_id: str | None = None
    quote_description: str | None = None
    unit: str | None = None
    unit_code: str | None = None
    vat_rate: float | None = None
    vat_withholding_rate: float | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class ProductResponse(BaseModel):
    data: Product


class ProductListResponse(BaseModel):
    data: list[Product]
    meta: Meta | None = None


class DealLineItemInput(BaseModel):
    id: int | None = None
    product_id: int | None = None
    product_code: str | None = None
    product_external_id: str | None = None
    name: str | None = None
    code: str | None = None
    quantity: float | None = None
    unit_price: float | None = None
    billing_frequency: str | None = None
    billing_cycles: int | None = None
    commissionable: bool | None = None
    communications_tax_rate: float | None = None
    discount_type: str | None = None
    discount_value: float | None = None
    excise_duty_type: str | None = None
    excise_duty_value: float | None = None
    installments: list[DealLineItemInstallment] | None = None
    starts_on: Date | None = None
    ends_on: Date | None = None
    vat_rate: float | None = None
    vat_withholding_rate: float | None = None


class DealCreate(BaseModel):
    name: str
    stage_id: int
    amount: float | None = None
    assigned_user_id: int | None = None
    company_id: int | None = None
    company_ids: list[int] | None = None
    contact_id: int | None = None
    contact_ids: list[int] | None = None
    currency: str | None = None
    custom_fields: dict[str, Any] | None = None
    expected_close_on: Date | None = None
    external_id: str | int | None = None
    line_items: list[DealLineItemInput] | None = None
    sdr_user_id: int | None = None
    service_starts_on: Date | None = None


DealCreateRequest = DealCreate


class DealUpdate(BaseModel):
    name: str | None = None
    amount: float | None = None
    assigned_user_id: int | None = None
    company_id: int | None = None
    company_ids: list[int] | None = None
    contact_id: int | None = None
    contact_ids: list[int] | None = None
    currency: str | None = None
    custom_fields: dict[str, Any] | None = None
    expected_close_on: Date | None = None
    external_id: str | int | None = None
    lock_reason: str | None = None
    lost_reason_id: int | None = None
    quote_payment_enabled: bool | None = None
    sdr_user_id: int | None = None
    service_starts_on: Date | None = None


DealUpdateRequest = DealUpdate


class DealLineItemsReplace(BaseModel):
    base_version: str
    line_items: list[DealLineItemInput]
    difference_behavior: str | None = None
    difference_note: str | None = None
    lock_reason: str | None = None


DealLineItemsReplaceRequest = DealLineItemsReplace


class DealStageUpdate(BaseModel):
    stage_id: int


DealStageRequest = DealStageUpdate


class DealWonRequest(BaseModel):
    lock_reason: str | None = None


class DealLostRequest(BaseModel):
    lost_reason_id: int | None = None
    lock_reason: str | None = None


class DealReopenRequest(BaseModel):
    stage_id: int | None = None
    lock_reason: str | None = None


class DealEndCloseItem(BaseModel):
    deal_id: int
    lost_reason_id: int | None = None


class DealEndCreate(BaseModel):
    ended_on: Date
    churn_reason_id: int | None = None
    close: list[DealEndCloseItem] | None = None
    lock_reason: str | None = None
    note: str | None = None
    upsell_ids: list[int] | None = None


DealEndCreateRequest = DealEndCreate


class DealEndUpdate(BaseModel):
    ended_on: Date | None = None
    churn_reason_id: int | None = None
    lock_reason: str | None = None
    note: str | None = None


DealEndUpdateRequest = DealEndUpdate


class DealEndRemove(BaseModel):
    reason: str
    lock_reason: str | None = None
    with_upsells: bool | None = None


DealEndRemoveRequest = DealEndRemove


class PaymentScheduleListResponse(BaseModel):
    data: list[PaymentDue]
    meta: Meta | None = None
    planned_installments: list[dict[str, Any]] | None = None


class PriorAnswerRequest(BaseModel):
    answer: str


class PriorAnswerResponse(BaseModel):
    data: list[PaymentDue]


class PaymentDueUpdate(BaseModel):
    external_id: str | int | None = None
    amount: float | None = None
    due_on: Date | None = None
    lock_reason: str | None = None
    locked: bool | None = None
    reason: str | None = None


PaymentDueUpdateRequest = PaymentDueUpdate


class PaymentDueResponse(BaseModel):
    data: PaymentDue


class PaymentUserRef(BaseModel):
    id: int
    full_name: str | None = None
    email: str | None = None


class PaymentRefundServiceLine(BaseModel):
    due_id: int
    item_index: int
    code: str | None = None
    deal_line_item_id: int | None = None
    name: str | None = None


class PaymentRefundService(BaseModel):
    decision: str
    decided_at: datetime | None = None
    decided_by: PaymentUserRef | None = None
    ends_on: Date | None = None
    followup_error: str | None = None
    lines: list[PaymentRefundServiceLine] = []
    note: str | None = None
    remove_lines: bool | None = None


class PaymentRefundServiceInputLine(BaseModel):
    due_id: int
    item_index: int


class PaymentRefundServiceInput(BaseModel):
    decision: str | None = None
    churn_reason_id: int | None = None
    ends_on: Date | None = None
    lines: list[PaymentRefundServiceInputLine] | None = None
    note: str | None = None
    remove_lines: bool | None = None


class PaymentRefund(BaseModel):
    id: int
    amount: float
    method: str
    refunded_on: Date
    kind: str | None = None
    status: str | None = None
    source: str | None = None
    external_id: str | None = None
    failure_reason: str | None = None
    method_detail: str | None = None
    note: str | None = None
    service: PaymentRefundService | None = None
    created_at: datetime | None = None


class PaymentRefundCreate(BaseModel):
    refunded_on: Date
    amount: float
    method: str
    external_id: str | int | None = None
    method_detail: str | None = None
    note: str | None = None
    service: PaymentRefundServiceInput | None = None


PaymentRefundCreateRequest = PaymentRefundCreate


class PaymentAllocation(BaseModel):
    amount: float
    due: PaymentDue | None = None


class Payment(BaseModel):
    id: int
    amount: float
    currency: str
    method: str
    paid_on: Date
    status: str | None = None
    source: str | None = None
    deal: dict[str, Any] | None = None
    allocations: list[PaymentAllocation] = []
    charge_group_id: int | None = None
    dispute: dict[str, Any] | None = None
    external_id: str | None = None
    failure: dict[str, Any] | None = None
    fulfillments: list[PaymentFulfillment] = []
    method_detail: str | None = None
    note: str | None = None
    provider: str | None = None
    receipt_id: int | None = None
    recorded_by: PaymentUserRef | None = None
    refunded_amount: float | None = None
    refunds: list[PaymentRefund] = []
    unallocated_amount: float | None = None
    void_reason: str | None = None
    voided_at: datetime | None = None
    voided_by: PaymentUserRef | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None


class PaymentResponse(BaseModel):
    data: Payment


class PaymentListResponse(BaseModel):
    data: list[Payment]
    meta: Meta | None = None


class PaymentRefundResponse(BaseModel):
    data: PaymentRefund
    payment: Payment | None = None


class PaymentCreate(BaseModel):
    paid_on: Date
    amount: float
    method: str
    currency: str | None = None
    external_id: str | int | None = None
    method_detail: str | None = None
    note: str | None = None


PaymentCreateRequest = PaymentCreate


class PaymentVoidRequest(BaseModel):
    reason: str


class CustomerPortalSessionCreate(BaseModel):
    company_id: int | None = None
    company_external_id: str | None = None
    contact_id: int | None = None
    flow: str | None = None
    return_url: str | None = None


CustomerPortalSessionRequest = CustomerPortalSessionCreate


class CustomerPortalSessionResponse(BaseModel):
    url: str
    expires_at: datetime


class WebhookEventType(BaseModel):
    type: str
    accepted_scopes: list[str] = []


class WebhookEventTypeListResponse(BaseModel):
    data: list[WebhookEventType]


class WebhookHealthFailure(BaseModel):
    at: datetime | None = None
    delivery_id: int | None = None
    error_type: str | None = None
    event_type: str | None = None
    status_code: int | None = None


class WebhookHealth(BaseModel):
    avg_duration_ms: int | None = None
    failed: int | None = None
    health_state: str | None = None
    last_delivery_at: datetime | None = None
    last_failure: WebhookHealthFailure | None = None
    last_success_at: datetime | None = None
    next_attempt_at: datetime | None = None
    pending: int | None = None
    succeeded: int | None = None
    success_rate: int | None = None
    total: int | None = None


class Webhook(BaseModel):
    id: str
    name: str
    url: str
    event_types: list[str] = []
    state: str | None = None
    description: str | None = None
    created_by_user_id: int | None = None
    disabled_at: datetime | None = None
    disabled_reason: str | None = None
    health: WebhookHealth | None = None
    include_recording_links: bool | None = None
    oauth_application_id: str | None = None
    recording_links_effective: bool | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class WebhookResponse(BaseModel):
    data: Webhook


class WebhookListResponse(BaseModel):
    data: list[Webhook]


class WebhookWithSecret(Webhook):
    secret: str | None = None
    previous_secret_expires_at: datetime | None = None


class WebhookSecretResponse(BaseModel):
    data: WebhookWithSecret


class WebhookCreate(BaseModel):
    name: str
    url: str
    event_types: list[str]
    description: str | None = None
    include_recording_links: bool | None = None


WebhookCreateRequest = WebhookCreate


class WebhookUpdate(BaseModel):
    name: str | None = None
    url: str | None = None
    event_types: list[str] | None = None
    description: str | None = None
    include_recording_links: bool | None = None
    state: str | None = None


WebhookUpdateRequest = WebhookUpdate


class WebhookAttempt(BaseModel):
    attempt: int
    duration_ms: int | None = None
    error_message: str | None = None
    error_type: str | None = None
    inserted_at: datetime | None = None
    response_body: str | None = None
    status_code: int | None = None
    trigger: str | None = None


class WebhookDelivery(BaseModel):
    id: int
    event_id: str | None = None
    event_type: str | None = None
    status: str | None = None
    attempt_count: int | None = None
    attempts: list[WebhookAttempt] = []
    failed_at: datetime | None = None
    inserted_at: datetime | None = None
    last_error_type: str | None = None
    last_status_code: int | None = None
    next_attempt_at: datetime | None = None
    occurred_at: datetime | None = None
    payload: dict[str, Any] | None = None
    succeeded_at: datetime | None = None


class WebhookDeliveryResponse(BaseModel):
    data: WebhookDelivery


class WebhookDeliveryListResponse(BaseModel):
    data: list[WebhookDelivery]
    meta: Meta | None = None


class WebhookResendData(BaseModel):
    delivery_id: int
    queued: bool


class WebhookResendResponse(BaseModel):
    data: WebhookResendData


class WebhookResendRangeRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    from_: datetime = Field(alias="from")
    to: datetime
    type: str | None = None


class WebhookResendRangeData(BaseModel):
    cap: int
    queued: int


class WebhookResendRangeResponse(BaseModel):
    data: WebhookResendRangeData


# ==========================================
# NEW MODELS (Sales & Feedback - Dec 2026)
# ==========================================


class DealAutomaticActionsUpdate(BaseModel):
    enabled: bool
    reason: str
    lock_reason: str | None = None


DealAutomaticActionsRequest = DealAutomaticActionsUpdate


class DealPaymentTermsUpdate(BaseModel):
    last_day: DealPaymentTermsLastDay | None = None
    request: DealPaymentTermsRequestRule | None = None
    note: str | None = None
    lock_reason: str | None = None


DealPaymentTermsRequest = DealPaymentTermsUpdate


class DealPaymentTermsData(BaseModel):
    automatic_actions: DealAutomaticActions | None = None
    payment_terms: DealPaymentTerms | None = None


class DealPaymentTermsResponse(BaseModel):
    data: DealPaymentTermsData


class DealLineEndEarlyCreate(BaseModel):
    ended_on: Date
    reason: str
    difference_behavior: str | None = None
    lock_reason: str | None = None


DealLineEndEarlyRequest = DealLineEndEarlyCreate


class DealLineEndEarlyCancel(BaseModel):
    lock_reason: str | None = None


DealLineEndEarlyCancelRequest = DealLineEndEarlyCancel


class IdeaStatus(BaseModel):
    key: str
    name: str


class IdeaTopic(BaseModel):
    id: int
    name: str


class Idea(BaseModel):
    id: int
    title: str
    type: str
    body: str | None = None
    comments: int | None = None
    votes: int | None = None
    published: bool | None = None
    visibility: str | None = None
    status: IdeaStatus | None = None
    topic: IdeaTopic | None = None
    owner_user_id: int | None = None
    issue_url: str | None = None
    merged_into_id: int | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class IdeaResponse(BaseModel):
    data: Idea


class IdeaListResponse(BaseModel):
    data: list[Idea]
    meta: Meta | None = None


class IdeaCreate(BaseModel):
    title: str
    type: str
    body: str | None = None
    contact_id: int | None = None
    topic_id: int | None = None


IdeaCreateRequest = IdeaCreate


class IdeaUpdate(BaseModel):
    title: str | None = None
    type: str | None = None
    body: str | None = None
    issue_url: str | None = None
    owner_user_id: int | None = None
    topic_id: int | None = None
    visibility: str | None = None


IdeaUpdateRequest = IdeaUpdate


class IdeaComment(BaseModel):
    id: int
    idea_id: int
    body: str
    internal: bool | None = None
    official: bool | None = None
    inserted_at: datetime | None = None


class IdeaCommentCreate(BaseModel):
    body: str
    internal: bool | None = None
    official: bool | None = None


IdeaCommentRequest = IdeaCommentCreate


class IdeaCommentResponse(BaseModel):
    data: IdeaComment


class IdeaMergeCreate(BaseModel):
    target_id: int


IdeaMergeRequest = IdeaMergeCreate


class IdeaStatusUpdate(BaseModel):
    status: str
    notify_followers: bool
    message: str | None = None


IdeaStatusRequest = IdeaStatusUpdate


class IdeaTicketLinkCreate(BaseModel):
    ticket_id: int


IdeaTicketLinkRequest = IdeaTicketLinkCreate


class IdeaVoteCreate(BaseModel):
    contact_id: int


IdeaVoteRequest = IdeaVoteCreate


class Announcement(BaseModel):
    id: int
    title: str
    body: str
    idea_ids: list[int] = []
    published_at: datetime | None = None
    inserted_at: datetime | None = None
    updated_at: datetime | None = None


class AnnouncementPublishMeta(BaseModel):
    recipients: int | None = None


class AnnouncementResponse(BaseModel):
    data: Announcement
    meta: AnnouncementPublishMeta | None = None


class AnnouncementListResponse(BaseModel):
    data: list[Announcement]
    meta: Meta | None = None


class AnnouncementCreate(BaseModel):
    title: str
    body: str
    idea_ids: list[int] | None = None


AnnouncementCreateRequest = AnnouncementCreate


class IdeaPublishRequest(BaseModel):
    send_emails: bool


AnnouncementPublish = IdeaPublishRequest
