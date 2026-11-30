// Send visitors (and Google) from the Cloudflare preview address and www
// to the real domain, keeping the same page path. Preview deployments
// (e.g. abc123.ovenbbqrevive-site.pages.dev) are left alone.
const CANONICAL_HOST = 'ovenbbqrevive.co.uk';
const REDIRECT_HOSTS = ['ovenbbqrevive-site.pages.dev', 'www.ovenbbqrevive.co.uk'];

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (REDIRECT_HOSTS.includes(url.hostname)) {
    url.hostname = CANONICAL_HOST;
    url.protocol = 'https:';
    url.port = '';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
