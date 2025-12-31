def should_delete(sender, labels):
    """
    Returns True only if the email is from Internshala, Unstop, LinkedIn,
    or Gmail Promotions category. Otherwise, returns False.
    """
    sender = sender.lower()

    # Only these domains will be deleted
    delete_domains = [
        'internshala.com',
        'mail.internshala.com',
        'unstop.email',
        'dare2compete.news',
        'linkedin.com'
    ]

    # 1️⃣ Delete if sender domain matches exactly
    for domain in delete_domains:
        if domain in sender:
            return True

    # 2️⃣ Delete if Gmail already classified as Promotions
    if 'CATEGORY_PROMOTIONS' in labels:
        return True

    # Otherwise KEEP
    return False
