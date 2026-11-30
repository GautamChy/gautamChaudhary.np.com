from django.conf import settings


def site_info(request):
    """Makes `owner` (your name, email, links) available in every template."""
    return {'owner': settings.SITE_OWNER}