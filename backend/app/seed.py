from app.database import Base, engine, SessionLocal
from app.models import Creator, Email, EmailAnalysis

# Make sure the tables exist.
Base.metadata.create_all(bind=engine)

def seed_database():
    db = SessionLocal()

    try:
        # Avoid inserting duplicate sample data.
        if db.query(Email).count() > 0:
            print("Sample data already exists. Skipping.")
            return

        creator = Creator(
            name="Alex Morgan",
            platforms=["Instagram", "TikTok", "YouTube"],
            niche="Fitness and lifestyle",
            follower_count=125000,
            audience_demographics={
                "primary_age": "18-34",
                "primary_location": "United States",
            },
            sponsorship_rates={
                "instagram_reel": 2500,
                "tiktok_video": 2000,
                "youtube_integration": 5000,
            },
            brand_preferences=["Fitness", "Lifestyle", "Wellness"],
            brand_exclusions=["Gambling", "Tobacco"],
        )

        db.add(creator)
        db.flush()

        samples = [
            {
                "sender_name": "Sarah Mitchell",
                "sender_email": "sarah@example.com",
                "brand_name": "Aster Athletics",
                "subject": "Partnership opportunity — Spring campaign",
                "body": "Hi Alex,\n\nI've been following your fitness and lifestyle content and think you'd be a great fit for our upcoming spring campaign at Aster Athletics.\n\nWe're proposing a $4,500 partnership for two Instagram Reels and three story frames. We'd love to have the first Reel published by March 15. The proposed usage rights would cover organic reposting on our social channels for 90 days.\n\nLet me know if you're interested!\n\nBest,\nSarah",
                "thread_id": "aster-spring-001",
                "analysis": {
                    "email_category": "Brand inquiry",
                    "opportunity_summary": "Aster Athletics proposes a $4,500 spring campaign with two Instagram Reels and three story frames. The brand requests 90 days of organic reposting rights.",
                    "proposed_budget": "$4,500",
                    "deliverables": ["2 Instagram Reels", "3 Instagram Story frames"],
                    "platforms": ["Instagram"],
                    "deadlines": ["First Reel by March 15"],
                    "usage_rights": "90 days of organic reposting on brand social channels.",
                    "exclusivity_terms": None,
                    "payment_terms": None,
                    "missing_information": ["Payment schedule", "Whether production costs are included"],
                    "creator_fit_score": 92,
                    "risk_level": "Low",
                    "risk_reasons": [],
                    "recommended_action": "Express interest and clarify payment terms and usage scope.",
                    "recommended_reply": "Hi Sarah,\n\nThanks for reaching out! This sounds like a great fit, and I'd love to learn more about the spring campaign.\n\nCould you confirm whether the 90-day usage is limited to organic reposting, and whether there are any exclusivity requirements?\n\nBest,\nAlex",
                },
            },
            {
                "sender_name": "James Chen",
                "sender_email": "james@example.com",
                "brand_name": "Nova Hydration",
                "subject": "Re: Collaboration rates",
                "body": "Hi Alex,\n\nThanks for sharing your rate card. We have a budget of $2,000 for this campaign. Would you consider one TikTok video and a 30-day link in bio placement at that rate?\n\nWe'd also like to discuss category exclusivity for the campaign period.\n\nBest,\nJames",
                "thread_id": "nova-negotiation-002",
                "analysis": {
                    "email_category": "Negotiation",
                    "opportunity_summary": "Nova Hydration offers $2,000 for one TikTok video and a 30-day link placement. Category exclusivity is mentioned but not defined.",
                    "proposed_budget": "$2,000",
                    "deliverables": ["1 TikTok video", "30-day link in bio"],
                    "platforms": ["TikTok"],
                    "deadlines": [],
                    "usage_rights": None,
                    "exclusivity_terms": "Category exclusivity mentioned; scope and duration unspecified.",
                    "payment_terms": None,
                    "missing_information": ["Exclusivity scope", "Exclusivity duration", "Payment terms"],
                    "creator_fit_score": 85,
                    "risk_level": "Medium",
                    "risk_reasons": ["Undefined exclusivity terms"],
                    "recommended_action": "Clarify exclusivity before accepting the offer.",
                    "recommended_reply": "Hi James,\n\nThanks for getting back to me. I'm open to discussing the $2,000 proposal. Could you clarify the category exclusivity period and which competing brands it would cover?\n\nBest,\nAlex",
                },
            },
            {
                "sender_name": "Emily Parker",
                "sender_email": "emily@example.com",
                "brand_name": "Lumen Skincare",
                "subject": "Following up on our proposal",
                "body": "Hi Alex,\n\nJust following up on the proposal I sent last week for our Lumen Skincare launch. We'd still love to have you involved.\n\nLet me know if you have any questions or would like to discuss the deliverables.\n\nBest,\nEmily",
                "thread_id": "lumen-launch-003",
                "analysis": {
                    "email_category": "Follow-up",
                    "opportunity_summary": "Lumen Skincare is following up on a previous $3,200 proposal. No new terms have been introduced in this message.",
                    "proposed_budget": "$3,200",
                    "deliverables": ["1 Instagram Reel", "2 Story frames"],
                    "platforms": ["Instagram"],
                    "deadlines": [],
                    "usage_rights": None,
                    "exclusivity_terms": None,
                    "payment_terms": None,
                    "missing_information": ["Original proposal details", "Campaign deadline"],
                    "creator_fit_score": 78,
                    "risk_level": "Low",
                    "risk_reasons": [],
                    "recommended_action": "Review the original proposal and respond with an update.",
                    "recommended_reply": "Hi Emily,\n\nThanks for following up! I'd be happy to discuss the campaign further. Could you resend the original proposal so I can review the details?\n\nBest,\nAlex",
                },
            },
            {
                "sender_name": "Unknown Sender",
                "sender_email": "unknown@example.invalid",
                "brand_name": "Global Brand Partners",
                "subject": "URGENT: Exclusive ambassador payment",
                "body": "Congratulations! You have been selected for an exclusive ambassador partnership. To receive your advance payment, reply with your bank account details and creator platform login credentials. This offer expires today.",
                "thread_id": "unknown-offer-004",
                "analysis": {
                    "email_category": "Potential scam",
                    "opportunity_summary": "The sender requests sensitive account information and uses urgency to pressure the recipient. The offer has not been verified.",
                    "proposed_budget": None,
                    "deliverables": [],
                    "platforms": [],
                    "deadlines": [],
                    "usage_rights": None,
                    "exclusivity_terms": None,
                    "payment_terms": "Unspecified advance payment; requests bank details.",
                    "missing_information": ["Verified sender identity", "Legitimate contract and offer details"],
                    "creator_fit_score": 0,
                    "risk_level": "High",
                    "risk_reasons": ["Requests login credentials", "Requests financial information", "Uses artificial urgency"],
                    "recommended_action": "Do not reply or provide credentials. Verify the sender independently and report the message if suspicious.",
                    "recommended_reply": None,
                },
            },
            {
                "sender_name": "Olivia Brooks",
                "sender_email": "olivia@example.com",
                "brand_name": "Form & Field",
                "subject": "Campaign contract and next steps",
                "body": "Hi Alex,\n\nAttached is the updated agreement for the Form & Field campaign. The payment schedule is net 45 after the final deliverable is approved. Please review the usage rights section and let us know if you have any questions.\n\nBest,\nOlivia",
                "thread_id": "form-field-contract-005",
                "analysis": {
                    "email_category": "Existing deal",
                    "opportunity_summary": "Form & Field has sent an updated agreement for a $5,000 campaign. Payment is net 45 after final approval. Usage rights need review.",
                    "proposed_budget": "$5,000",
                    "deliverables": ["1 YouTube integration", "2 Instagram Stories"],
                    "platforms": ["YouTube", "Instagram"],
                    "deadlines": [],
                    "usage_rights": "Usage rights section requires review in the agreement.",
                    "exclusivity_terms": None,
                    "payment_terms": "Net 45 after final deliverable approval.",
                    "missing_information": ["Exact usage rights and licensing scope"],
                    "creator_fit_score": 88,
                    "risk_level": "Medium",
                    "risk_reasons": ["Contract usage rights have not yet been reviewed"],
                    "recommended_action": "Review the agreement, especially usage rights and payment conditions, before signing.",
                    "recommended_reply": "Hi Olivia,\n\nThanks for sending this over. I'll review the updated agreement, particularly the usage rights and payment terms, and get back to you with any questions.\n\nBest,\nAlex",
                },
            },
        ]

        for index, sample in enumerate(samples):
            analysis_data = sample.pop("analysis")

            email = Email(
                creator_id=creator.id,
                thread_id=sample.pop("thread_id"),
                sender_name=sample["sender_name"],
                sender_email=sample["sender_email"],
                brand_name=sample["brand_name"],
                subject=sample["subject"],
                body=sample["body"],
                is_read=index not in (0, 1, 3),
            )

            email.analysis = EmailAnalysis(**analysis_data)
            db.add(email)

        db.commit()
        print(f"Successfully inserted {len(samples)} sample emails.")

    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()