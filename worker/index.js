// www.pedper.com → pedper.com kalıcı (301) yönlendirmesi.
// Diğer tüm istekler docs/ klasöründeki statik siteye gider.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.pedper.com") {
      url.hostname = "pedper.com";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
