// 배포 제외 경로를 404로 막는다.
// Cloudflare Pages(프로젝트 mchome)는 저장소 루트 전체를 그대로 올리고, 올리지 않을 파일을 고르는 기능이 없다.
// 이 함수는 _routes.json의 include 경로에서만 실행된다(그 밖의 요청은 함수 호출 없이 정적 파일로 바로 응답).
// 경로 목록은 _routes.json과 같아야 한다 — tools/check.py가 둘을 대조한다.
const PRIVATE = [
  "/docs/", "/data/", "/tools/", "/partials/", "/functions/", "/.claude/",
  "/README.md", "/.htaccess", "/.gitignore", "/.gitattributes",
];

export async function onRequest(context) {
  const raw = new URL(context.request.url).pathname;
  let path = raw;
  try { path = decodeURIComponent(raw); } catch (e) { /* 잘못된 인코딩은 원래 값으로 비교 */ }
  const hit = PRIVATE.some((p) => (p.endsWith("/") ? path === p.slice(0, -1) || path.startsWith(p) : path === p));
  if (!hit) return context.next(); // 목록 밖이면 평소대로(안전장치)
  return new Response("Not Found\n", {
    status: 404,
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "no-store",
      "X-Robots-Tag": "noindex",
      "X-MC-Blocked": "1",
    },
  });
}
