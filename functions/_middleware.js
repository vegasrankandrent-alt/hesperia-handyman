// Send the bare domain and the default pages.dev address to the canonical www site.
const CANONICAL = 'www.hesperiahandyman.com';
const REDIRECT_HOSTS = ['hesperiahandyman.com', 'hesperia-handyman.pages.dev'];

export async function onRequest(context) {
  const url = new URL(context.request.url);
  if (REDIRECT_HOSTS.includes(url.hostname)) {
    url.hostname = CANONICAL;
    url.protocol = 'https:';
    url.port = '';
    return Response.redirect(url.toString(), 301);
  }
  return context.next();
}
