
from database.models import ObjectCategory, Object, FAQ


def test_faq_can_be_created(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    faq = FAQ(
        question="How do I clean the machine?",
        answer="Use the cleaning program."
    )

    object.faqs.append(faq)

    session.add(object)
    session.commit()

    assert faq.id is not None
    assert faq.object_id == object.id
    assert faq.question == "How do I clean the machine?"
    assert faq.answer == "Use the cleaning program."


def test_object_can_have_multiple_faqs(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    object.faqs.extend([
        FAQ(
            question="How do I clean it?",
            answer="Use the cleaning program."
        ),
        FAQ(
            question="How do I turn it on?",
            answer="Press the power button."
        )
    ])

    session.add(object)
    session.commit()

    assert len(object.faqs) == 2
