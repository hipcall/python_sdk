from datetime import date, datetime

import pytest

from hipcall_sdk.client import AsyncClient, Client
from hipcall_sdk.exceptions import HipcallAPIException, NotFoundException
from hipcall_sdk.models import (
    ActivityCreate,
    AnnouncementCallCreate,
    AnnouncementCallTts,
    AnnouncementCreate,
    CallDealUpdate,
    CommentCreate,
    ContactCreate,
    CustomerPortalSessionCreate,
    DealAutomaticActionsUpdate,
    DealCreate,
    DealLineEndEarlyCreate,
    DealPaymentTermsLastDay,
    DealPaymentTermsUpdate,
    DispositionUpdate,
    IdeaCommentCreate,
    IdeaCreate,
    IdeaMergeCreate,
    IdeaPublishRequest,
    IdeaStatusUpdate,
    IdeaTicketLinkCreate,
    IdeaVoteCreate,
    KnowledgeBaseArticleSubmit,
    SipConnectionCreate,
    SpeedDialCreate,
    TagCreate,
    TaskCreate,
    TaskUpdate,
    WebhookCreate,
    WebhookResendRangeRequest,
)
from tests.fakes import FakeAsyncSession, FakeSession

BASE = "https://use.hipcall.com.tr"


CONTACT = {"id": 1, "first_name": "John"}


def make_client(session):
    client = Client("dummy_api_key")
    client.session = session
    return client


def test_get_contact():
    session = FakeSession(payload={"data": CONTACT})
    result = make_client(session).get_contact(1)

    assert result.data.id == 1
    assert session.calls[0][:2] == ("GET", f"{BASE}/api/v3/contacts/1")


def test_get_contacts_params_drop_none():
    session = FakeSession(
        payload={"data": [CONTACT], "meta": {"count": 1, "limit": 5, "offset": 0}}
    )
    make_client(session).get_contacts(limit=5, q="john")

    params = session.calls[0][2]["params"]
    assert params == {"limit": 5, "offset": 0, "q": "john"}


def test_create_contact_sends_flat_body():
    session = FakeSession(payload={"data": CONTACT})
    make_client(session).create_contact(ContactCreate(first_name="John"))

    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("POST", f"{BASE}/api/v3/contacts")
    assert kwargs["json"] == {"first_name": "John"}


def test_create_task_wraps_body_in_data():
    session = FakeSession(payload={"data": {"id": 1, "name": "x", "done": False}})
    make_client(session).create_task(TaskCreate(name="x"))

    assert session.calls[0][2]["json"] == {"data": {"name": "x"}}


def test_update_task_uses_patch():
    session = FakeSession(payload={"data": {"id": 1, "name": "y", "done": True}})
    make_client(session).update_task(1, TaskUpdate(done=True))

    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("PATCH", f"{BASE}/api/v3/tasks/1")
    assert kwargs["json"] == {"done": True}


def test_get_calls_bracket_filters():
    session = FakeSession(
        payload={"data": [], "meta": {"count": 0, "limit": 10, "offset": 0}}
    )
    make_client(session).get_calls(missing_call=True, user_id=3)

    params = session.calls[0][2]["params"]
    assert params["missing_call[eq]"] == "true"
    assert params["user_id[eq]"] == 3
    assert "direction[eq]" not in params


def test_add_tag_to_call_sends_tag_id():
    session = FakeSession(
        payload={"data": {"id": 1, "name": "vip", "color": "red", "color_name": "red"}}
    )
    make_client(session).add_call_tag("abc", TagCreate(tag_id=1))

    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("POST", f"{BASE}/api/v3/calls/abc/tags")
    assert kwargs["json"] == {"tag_id": 1}


def test_comment_body_is_flat_for_contacts():
    session = FakeSession(payload={"data": {"id": 1, "content": "hi"}})
    make_client(session).create_contact_comment(1, CommentCreate(content="hi"))

    assert session.calls[0][2]["json"] == {"content": "hi"}


def test_lookup_by_phone_uses_number_param():
    session = FakeSession(payload={"data": {"contacts": [], "companies": []}})
    make_client(session).lookup_by_phone("+905326202911")

    assert session.calls[0][2]["params"] == {"number": "+905326202911"}


def test_delete_returns_none_on_204():
    session = FakeSession(status=204)
    result = make_client(session).delete_contact_tag(1, 2)

    assert result is None
    assert session.calls[0][:2] == ("DELETE", f"{BASE}/api/v3/contacts/1/tags/2")


def test_delete_raises_on_404():
    session = FakeSession(status=404, text='{"errors": {"detail": "Not Found"}}')

    with pytest.raises(NotFoundException):
        make_client(session).delete_contact_tag(1, 2)


@pytest.mark.asyncio
async def test_async_get_contact():
    client = AsyncClient("dummy_api_key")
    client.session = FakeAsyncSession(payload={"data": CONTACT})

    result = await client.get_contact(1)

    assert result.data.id == 1
    assert client.session.calls[0][:2] == ("GET", f"{BASE}/api/v3/contacts/1")


@pytest.mark.asyncio
async def test_async_delete_returns_none_on_204():
    client = AsyncClient("dummy_api_key")
    client.session = FakeAsyncSession(status=204)

    assert await client.delete_company_tag(1, 2) is None
    assert client.session.calls[0][:2] == (
        "DELETE",
        f"{BASE}/api/v3/companies/1/tags/2",
    )


@pytest.mark.asyncio
async def test_async_create_task_wraps_body_in_data():
    client = AsyncClient("dummy_api_key")
    client.session = FakeAsyncSession(
        payload={"data": {"id": 1, "name": "x", "done": False}}
    )

    await client.create_task(TaskCreate(name="x"))

    assert client.session.calls[0][2]["json"] == {"data": {"name": "x"}}


def test_get_contacts_parses_meta():
    session = FakeSession(
        payload={"data": [CONTACT], "meta": {"count": 42, "limit": 5, "offset": 10}}
    )
    result = make_client(session).get_contacts(limit=5, offset=10)

    assert result.meta.count == 42
    assert result.meta.offset == 10
    assert result.data[0].first_name == "John"


def test_get_call_sends_date_param():
    session = FakeSession(
        payload={
            "data": {
                "uuid": "abc",
                "started_at": "2026-10-21T09:00:00Z",
                "ended_at": "2026-10-21T09:01:00Z",
                "direction": "inbound",
            }
        }
    )
    result = make_client(session).get_call("abc", "2026-10-21")

    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("GET", f"{BASE}/api/v3/calls/abc")
    assert kwargs["params"] == {"date": "2026-10-21"}
    assert result.data.started_at.year == 2026


def test_call_and_bridge_minimal_body():
    session = FakeSession(payload={"data": {"id": "xyz"}})
    result = make_client(session).call_and_bridge(3, "905326202911")

    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("POST", f"{BASE}/api/v3/users/3/call")
    assert kwargs["json"] == {"callee_number": "905326202911", "ring_user_first": True}
    assert result.data.id == "xyz"


def test_call_and_bridge_optional_fields():
    session = FakeSession(payload={"data": {"id": "xyz"}})
    make_client(session).call_and_bridge(
        3,
        "905326202911",
        ring_user_first=False,
        call_masking=False,
        call_masking_name="Support",
    )

    assert session.calls[0][2]["json"] == {
        "callee_number": "905326202911",
        "ring_user_first": False,
        "call_masking": False,
        "call_masking_name": "Support",
    }


@pytest.mark.asyncio
async def test_async_call_and_bridge_optional_fields():
    client = AsyncClient("dummy_api_key")
    client.session = FakeAsyncSession(payload={"data": {"id": "xyz"}})

    result = await client.call_and_bridge(
        3,
        "905326202911",
        ring_user_first=False,
        call_masking=False,
        call_masking_name="Support",
    )

    verb, url, kwargs = client.session.calls[0]
    assert (verb, url) == ("POST", f"{BASE}/api/v3/users/3/call")
    assert kwargs["json"] == {
        "callee_number": "905326202911",
        "ring_user_first": False,
        "call_masking": False,
        "call_masking_name": "Support",
    }
    assert result.data.id == "xyz"


@pytest.mark.parametrize("status", [500, 502])
@pytest.mark.parametrize("text", ["<html>Bad Gateway</html>", ""])
def test_non_json_error_body_raises_api_exception(status, text):
    session = FakeSession(status=status, text=text)

    with pytest.raises(HipcallAPIException) as exc_info:
        make_client(session).get_contact(1)

    assert exc_info.value.status_code == status
    assert str(exc_info.value)


@pytest.mark.asyncio
async def test_async_non_json_error_body_raises_api_exception():
    client = AsyncClient("dummy_api_key")
    client.session = FakeAsyncSession(status=502, text="<html>Bad Gateway</html>")

    with pytest.raises(HipcallAPIException) as exc_info:
        await client.get_contact(1)

    assert exc_info.value.content == {"raw": "<html>Bad Gateway</html>"}


@pytest.mark.asyncio
async def test_async_set_call_disposition_uses_put():
    client = AsyncClient("dummy_api_key")
    client.session = FakeAsyncSession(
        payload={"data": {"editable": True, "edit_window_minutes": 30}}
    )

    result = await client.set_call_disposition(
        "abc", DispositionUpdate(disposition_id=7)
    )

    verb, url, kwargs = client.session.calls[0]
    assert (verb, url) == ("PUT", f"{BASE}/api/v3/calls/abc/disposition")
    assert kwargs["json"] == {"disposition_id": 7}
    assert result.data.editable is True


def test_get_call_detail_with_list_call_flow():
    session = FakeSession(
        payload={
            "data": {
                "uuid": "17dea595-1234-5678-9abc-def012345678",
                "started_at": "2026-10-13T12:05:55Z",
                "ended_at": "2026-10-13T12:06:10Z",
                "direction": "outbound",
                "call_flow": [
                    {"action": "hangup", "destination": None, "timestamp": 1791893155}
                ],
            }
        }
    )
    client = make_client(session)
    call = client.get_call("17dea595-1234-5678-9abc-def012345678", "2026-10-13")
    assert call.data.uuid == "17dea595-1234-5678-9abc-def012345678"
    assert isinstance(call.data.call_flow, list)
    assert call.data.call_flow[0]["action"] == "hangup"


def test_create_activity():
    session = FakeSession(
        status=201,
        payload={
            "data": {
                "id": 81234,
                "type": "payment.received",
                "group": "added",
                "version": 1,
            }
        },
    )
    res = make_client(session).create_activity(
        ActivityCreate(
            type="payment.received",
            occurred_at=datetime(2026, 11, 6, 10, 0, 0),
            external_key="erp-invoice-1001",
            contact={"email": "ayse@example.com"},
            payload={"amount": "1250.50", "currency": "TRY"},
        )
    )
    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("POST", f"{BASE}/api/v3/activities")
    assert kwargs["json"]["external_key"] == "erp-invoice-1001"
    assert res.data.id == 81234


def test_get_content_articles_bracket_filters():
    session = FakeSession(
        payload={"data": [], "meta": {"limit": 10, "offset": 0, "total": 0}}
    )
    make_client(session).get_content_articles(
        3, category_id=41, status="published", external_key="call-forwarding"
    )
    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("GET", f"{BASE}/api/v3/contents/3/articles")
    assert kwargs["params"]["category_id[eq]"] == 41
    assert kwargs["params"]["status[eq]"] == "published"
    assert kwargs["params"]["external_key[eq]"] == "call-forwarding"


def test_submit_article_accepts_202():
    session = FakeSession(
        status=202,
        payload={
            "data": {
                "id": 15,
                "article_id": 812,
                "proposed_number": 2,
                "status": "pending",
            }
        },
    )
    res = make_client(session).submit_article(
        812, KnowledgeBaseArticleSubmit(change_note="Updated steps")
    )
    verb, url, kwargs = session.calls[0]
    assert (verb, url) == ("POST", f"{BASE}/api/v3/articles/812/submit")
    assert kwargs["json"] == {"change_note": "Updated steps"}
    assert res.data.status == "pending"


def test_get_products_bracket_filters():
    session = FakeSession(
        payload={"data": [], "meta": {"count": 0, "limit": 10, "offset": 0}}
    )
    make_client(session).get_products(
        active=True, code="KL-01", external_id="ERP-1", category_id=2
    )
    params = session.calls[0][2]["params"]
    assert params["active[eq]"] == "true"
    assert params["code[eq]"] == "KL-01"
    assert params["external_id[eq]"] == "ERP-1"
    assert params["category_id[eq]"] == 2


def test_create_deal_and_optional_state_bodies():
    session = FakeSession(
        status=201,
        payload={"data": {"id": 10, "name": "New Deal", "state": "waiting"}},
    )
    client = make_client(session)
    res = client.create_deal(DealCreate(name="New Deal", stage_id=12, amount=500.0))
    assert res.data.id == 10
    assert session.calls[0][2]["json"] == {
        "name": "New Deal",
        "stage_id": 12,
        "amount": 500.0,
    }

    session_won = FakeSession(
        payload={"data": {"id": 10, "name": "New Deal", "state": "won"}}
    )
    won_res = make_client(session_won).mark_deal_won(10)
    assert won_res.data.state == "won"
    assert session_won.calls[0] == ("POST", f"{BASE}/api/v3/deals/10/won", {"json": {}})


def test_announcement_call_and_call_deal():
    session = FakeSession(
        status=201,
        payload={"data": {"id": "070e93ac-c01f-4db1-b872-eadc591bcbc2"}},
    )
    res = make_client(session).create_announcement_call(
        AnnouncementCallCreate(
            number_id=1,
            callee_number="+905326202911",
            tts=AnnouncementCallTts(text="Hello", language="en-GB"),
        )
    )
    assert res.data.id == "070e93ac-c01f-4db1-b872-eadc591bcbc2"

    deal_session = FakeSession(
        payload={
            "data": {
                "deal": None,
                "link": None,
                "linked_by_user_id": None,
                "linked_at": None,
                "options": [],
                "excluded_deal_ids": [],
            }
        }
    )
    deal_res = make_client(deal_session).set_call_deal(
        "070e93ac-c01f-4db1-b872-eadc591bcbc2", CallDealUpdate(deal_id=112)
    )
    assert deal_res.data.deal is None
    assert deal_session.calls[0][:2] == (
        "PUT",
        f"{BASE}/api/v3/calls/070e93ac-c01f-4db1-b872-eadc591bcbc2/deal",
    )


def test_sip_connection_and_speed_dial():
    sip_session = FakeSession(
        status=201,
        payload={
            "data": {
                "id": 42,
                "name": "Voice agent",
                "username": "acme-voice-01",
                "password": "secret-password",
            }
        },
    )
    sip_res = make_client(sip_session).create_sip_connection(
        SipConnectionCreate(
            name="Voice agent",
            username="acme-voice-01",
            extension_number="4001",
            number_id=7,
        )
    )
    assert sip_res.data.password == "secret-password"

    sd_session = FakeSession(
        status=201,
        payload={
            "data": {
                "id": "6f1c2b9e-4d0a-4c7e-9a51-2f7d3b8e1c40",
                "name": "Order status",
                "extension_number": "7001",
            }
        },
    )
    sd_res = make_client(sd_session).create_speed_dial(
        SpeedDialCreate(
            name="Order status",
            extension_number="7001",
            web_service_url="https://agent.example.com/hipcall/speed-dial",
        )
    )
    assert sd_res.data.extension_number == "7001"


def test_lookup_by_linkedin_and_website():
    li_session = FakeSession(
        payload={
            "data": {
                "normalized": {
                    "url": "https://www.linkedin.com/company/acme",
                    "handle": "company/acme",
                },
                "contacts": [],
                "companies": [{"id": 4, "name": "Acme"}],
            }
        }
    )
    li_res = make_client(li_session).lookup_by_linkedin(
        "https://www.linkedin.com/company/acme"
    )
    assert li_res.data.normalized.handle == "company/acme"
    assert li_session.calls[0][2]["params"] == {
        "url": "https://www.linkedin.com/company/acme"
    }

    web_session = FakeSession(
        payload={
            "data": {
                "normalized": {
                    "url": "https://acme.com.tr",
                    "host": "acme.com.tr",
                    "domain": "acme.com.tr",
                },
                "contacts": [],
                "companies": [{"id": 4, "name": "Acme", "match": "exact_host"}],
            }
        }
    )
    web_res = make_client(web_session).lookup_by_website("https://acme.com.tr")
    assert web_res.data.companies[0].match == "exact_host"


def test_customer_portal_session():
    session = FakeSession(
        status=201,
        payload={
            "url": "https://pay.hipcall.com/s/123",
            "expires_at": "2026-11-30T14:00:00Z",
        },
    )
    res = make_client(session).create_customer_portal_session(
        CustomerPortalSessionCreate(company_id=4, flow="payments")
    )
    assert res.url == "https://pay.hipcall.com/s/123"


def test_webhook_endpoints_and_from_alias():
    create_session = FakeSession(
        status=201,
        payload={
            "data": {
                "id": "wh-1",
                "name": "CRM sync",
                "url": "https://example.com/hook",
                "event_types": ["call.ended"],
                "secret": "whsec_123",
            }
        },
    )
    wh = make_client(create_session).create_webhook(
        WebhookCreate(
            name="CRM sync",
            url="https://example.com/hook",
            event_types=["call.ended"],
        )
    )
    assert wh.data.secret == "whsec_123"

    deliv_session = FakeSession(
        payload={"data": [], "meta": {"count": 0, "limit": 10, "offset": 0}}
    )
    make_client(deliv_session).get_webhook_deliveries(
        "wh-1", from_="2026-10-20T00:00:00Z", to="2026-10-21T00:00:00Z"
    )
    assert deliv_session.calls[0][2]["params"]["from"] == "2026-10-20T00:00:00Z"

    resend_session = FakeSession(
        payload={"data": {"cap": 100, "queued": 3}},
    )
    resend_res = make_client(resend_session).resend_failed_webhook_deliveries(
        "wh-1",
        WebhookResendRangeRequest(
            from_=datetime(2026, 10, 20, 0, 0, 0),
            to=datetime(2026, 10, 21, 0, 0, 0),
            type="call.ended",
        ),
    )
    assert resend_res.data.queued == 3
    sent_json = resend_session.calls[0][2]["json"]
    assert "from" in sent_json and "from_" not in sent_json
    assert sent_json["type"] == "call.ended"


def test_deal_payment_terms_automatic_actions_and_line_early_end():
    terms_payload = {
        "data": {
            "automatic_actions": {
                "enabled": False,
                "follows_deal_id": None,
                "off_since": "2026-12-14T10:42:00Z",
                "reason": "Public body pays late",
            },
            "payment_terms": {
                "last_day": {"mode": "day_of_month", "day": 5},
                "request": None,
            },
        }
    }
    auto_session = FakeSession(payload=terms_payload)
    auto_res = make_client(auto_session).set_deal_automatic_actions(
        10,
        DealAutomaticActionsUpdate(enabled=False, reason="Public body pays late"),
    )
    assert auto_session.calls[0][:2] == (
        "PUT",
        f"{BASE}/api/v3/deals/10/automatic-actions",
    )
    assert auto_res.data.automatic_actions.enabled is False

    terms_session = FakeSession(payload=terms_payload)
    terms_res = make_client(terms_session).set_deal_payment_terms(
        10,
        DealPaymentTermsUpdate(
            last_day=DealPaymentTermsLastDay(mode="day_of_month", day=5),
            note="Clause 6.2",
        ),
    )
    assert terms_session.calls[0][:2] == (
        "PUT",
        f"{BASE}/api/v3/deals/10/payment-terms",
    )
    assert terms_res.data.payment_terms.last_day.day == 5

    end_session = FakeSession(payload={"data": {"id": 10, "name": "Acme"}})
    make_client(end_session).end_deal_line_early(
        10,
        7,
        DealLineEndEarlyCreate(ended_on=date(2027, 1, 15), reason="No longer needed"),
    )
    assert end_session.calls[0][:2] == (
        "POST",
        f"{BASE}/api/v3/deals/10/line-items/7/end-early",
    )

    cancel_session = FakeSession(payload={"data": {"id": 10, "name": "Acme"}})
    make_client(cancel_session).cancel_deal_line_early_end(10, 7)
    assert cancel_session.calls[0] == (
        "POST",
        f"{BASE}/api/v3/deals/10/line-items/7/end-early/cancel",
        {"json": {}},
    )


def test_feedback_ideas_and_announcements():
    idea_data = {
        "id": 42,
        "title": "Export calls to Excel",
        "type": "feature",
        "body": "A button on the call list.",
        "votes": 12,
        "status": {"key": "planned", "name": "Planned"},
    }

    list_session = FakeSession(
        payload={"data": [idea_data], "meta": {"count": 1, "limit": 20, "offset": 0}}
    )
    ideas = make_client(list_session).get_ideas(
        q="excel", type="feature", status="planned", topic_id=3, sort="votes"
    )
    assert ideas.data[0].id == 42
    assert list_session.calls[0][2]["params"] == {
        "limit": 20,
        "offset": 0,
        "q": "excel",
        "type": "feature",
        "status": "planned",
        "topic_id": 3,
        "sort": "votes",
    }

    create_session = FakeSession(status=201, payload={"data": idea_data})
    created = make_client(create_session).create_idea(
        IdeaCreate(title="Export calls to Excel", type="feature", contact_id=1201)
    )
    assert created.data.title == "Export calls to Excel"

    comment_session = FakeSession(
        status=201,
        payload={
            "data": {
                "id": 1,
                "idea_id": 42,
                "body": "Looking at it.",
                "official": True,
                "internal": False,
            }
        },
    )
    comment = make_client(comment_session).create_idea_comment(
        42, IdeaCommentCreate(body="Looking at it.", official=True)
    )
    assert comment.data.official is True

    for method_call, expected_verb, expected_path in [
        (
            lambda c: c.merge_idea(42, IdeaMergeCreate(target_id=17)),
            "POST",
            "/api/v3/ideas/42/merge",
        ),
        (
            lambda c: c.set_idea_status(
                42, IdeaStatusUpdate(status="planned", notify_followers=True)
            ),
            "POST",
            "/api/v3/ideas/42/status",
        ),
        (
            lambda c: c.link_idea_ticket(42, IdeaTicketLinkCreate(ticket_id=5531)),
            "POST",
            "/api/v3/ideas/42/tickets",
        ),
        (
            lambda c: c.unlink_idea_ticket(42, 5531),
            "DELETE",
            "/api/v3/ideas/42/tickets/5531",
        ),
        (
            lambda c: c.vote_idea(42, IdeaVoteCreate(contact_id=1201)),
            "POST",
            "/api/v3/ideas/42/votes",
        ),
    ]:
        s = FakeSession(payload={"data": idea_data})
        res = method_call(make_client(s))
        assert res.data.id == 42
        assert s.calls[0][:2] == (expected_verb, f"{BASE}{expected_path}")

    ann_data = {
        "id": 9,
        "title": "Excel export is here",
        "body": "You asked, we shipped.",
        "idea_ids": [42],
    }
    ann_create_session = FakeSession(status=201, payload={"data": ann_data})
    ann = make_client(ann_create_session).create_idea_announcement(
        AnnouncementCreate(
            title="Excel export is here",
            body="You asked, we shipped.",
            idea_ids=[42],
        )
    )
    assert ann.data.id == 9

    ann_pub_session = FakeSession(
        payload={"data": ann_data, "meta": {"recipients": 12}}
    )
    pub = make_client(ann_pub_session).publish_idea_announcement(
        9, IdeaPublishRequest(send_emails=True)
    )
    assert pub.meta.recipients == 12
    assert ann_pub_session.calls[0][:2] == (
        "POST",
        f"{BASE}/api/v3/idea-announcements/9/publish",
    )
