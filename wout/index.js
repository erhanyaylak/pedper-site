// worker/index.js
var index_default = {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname === "www.pedper.com") {
      url.hostname = "pedper.com";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  }
};
export {
  index_default as default
};
//# sourceMappingURL=index.js.map
