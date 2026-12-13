import os
import random

DEFAULT_SITE_URL = "https://hanyeye689.github.io/spin-metrics-kr"

def _resolve_site_url() -> str:
    # 1. Cloudflare Pages 构建时自带 CF_PAGES_URL 或 CF_PAGES_BRANCH
    cf_url = os.environ.get("CF_PAGES_URL", "").strip()
    if cf_url:
        return cf_url.rstrip("/")

    # 2. Vercel 构建时自带 VERCEL_URL 或 VERCEL_PROJECT_PRODUCTION_URL
    vercel_prod = os.environ.get("VERCEL_PROJECT_PRODUCTION_URL", "").strip()
    if vercel_prod:
        return f"https://{vercel_prod.rstrip('/')}"
    vercel_url = os.environ.get("VERCEL_URL", "").strip()
    if vercel_url:
        return f"https://{vercel_url.rstrip('/')}"

    # 3. 其余情况（如 GitHub Actions 或本地）保持原有默认地址
    return DEFAULT_SITE_URL.rstrip("/")

SITE_URL = _resolve_site_url()
REF_URL = "https://smeeda.com"
SITE_TITLE = "\uc628\ub77c\uc778 \uc2ac\ub86f \uc644\ubcbd \uac00\uc774\ub4dc | RTP\u00b7\ubcf4\ub108\uc2a4\u00b7\uc548\uc804 \uc774\uc6a9 \ucd1d\uc815\ub9ac"
KEYWORDS = "\uc628\ub77c\uc778 \uc2ac\ub86f, \uc2ac\ub86f\uba38\uc2e0, \uc2ac\ub86f RTP, \uc2ac\ub86f \ubcf4\ub108\uc2a4, \ubb34\ub8cc \uc2ac\ub86f, \uc2ac\ub86f \uc548\uc804 \uac00\uc774\ub4dc, \uce74\uc9c0\ub178 \uc2ac\ub86f"
SITE_DESC = "\uc628\ub77c\uc778 \uc2ac\ub86f\uc758 RTP, \ubcc0\ub3d9\uc131, \ubcf4\ub108\uc2a4 \ub864\ub9c1 \uc870\uac74\uacfc \uc548\uc804\ud55c \uc774\uc6a9 \uae30\uc900\uc744 \ud55c\ub208\uc5d0 \uc815\ub9ac\ud588\uc2b5\ub2c2\ub2e4. \ucd08\ubcf4\uc790\ub3c4 \uc27d\uac8c \uc774\ud574\ud560 \uc218 \uc788\ub294 \uc2e4\uc800 \uac00\uc774\ub4dc\uc644 \uc8fc\uc758\uc0ac\ud56d\uc744 \ud655\uc778\ud558\uc138\uc694."

class ImagePool:
    def __init__(self, total=112, seed=20261213):
        self.total = total
        self.rng = random.Random(seed)
        self.pool = []
        self.last = None
        self._refill()

    def _refill(self):
        arr = [f"/images/{i}.webp" for i in range(1, self.total + 1)]
        self.rng.shuffle(arr)
        if self.last and len(arr) > 1 and arr[0] == self.last:
            arr[0], arr[1] = arr[1], arr[0]
        self.pool = arr

    def next_img(self):
        if not self.pool:
            self._refill()
        val = self.pool.pop()
        if val == self.last:
            if not self.pool:
                self._refill()
            val = self.pool.pop()
        self.last = val
        return val