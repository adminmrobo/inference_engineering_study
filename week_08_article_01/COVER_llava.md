# 표지 지시문 — 08-A1 LLaVA — 그림을 글 토큰으로 바꿔 LLM에게 보여 준다

| 항목 | 내용 |
|---|---|
| 키 · 판 | cover_llava · L (16:9, 1600 이상) |
| 그림체 | 고해상도 16비트 RPG 픽셀아트(픽셀이 작고 촘촘하게), 흰 배경(낮의 연구실) |
| 주제 은유 | a photo frame on an easel being sliced into a glowing grid of small square tiles that float across a thin glass bridge and turn into a row of word cards entering a large friendly brain-shaped machine; a printing press stamping many question-and-answer cards |
| 여섯 식구 포즈 | center back, pointing at the thin glass bridge with a pointer / carrying a tray of glowing photo tiles toward the bridge / on the left facing right, holding a magnifier over two loose tiles (a strawberry tile and a yogurt cup tile), skeptical / on the right facing left, raising its abacus proudly next to a scoreboard / front left, lining up word cards into one neat row / front right, feeding cards into a small printing press and smiling |
| 방청석 | 미공개 X1(분홍 리본) · X2(베레모 · 청록 안경) · X3(고양이 귀 · 노란 방울) — 실루엣 그대로 앞줄에 |
| 대체 글 (alt) | 연구실 식구 여섯과 방청석 셋이 사진 조각이 글 토큰 줄로 바뀌는 통역 다리 앞에 모인 표지 |

**참고 이미지 (함께 올리기):** 여섯 식구 기본 그림 (GitHub `adminmrobo/fruitfly-lab-expressions`, 시아 · 모아는 `specs/sia`, `specs/moa`)과 X1~X3 실루엣 그림(캐릭터 팩 `webp/192/x1~x3`).

**지금 페이지에는** 대체 표지(여섯 식구 표정 그림 줄 세우기)가 들어가 있습니다. 그림을 받으면 `LANCZOS`로 1600×900, 220 KB 이하 WebP로 줄여 표지 블록을 바꿉니다.

**Genspark에 붙여 넣기 ↓**
```
웹페이지 맨 위에 거는 표지 그림 1장을 만들어 줘.
- 비율 16:9, 가로 1600px 이상에서 직접 그린 고해상도 16비트 픽셀아트(픽셀이 작고 촘촘하게, 얼굴 · 손 · 소품이 세밀하게), 흰 배경
- 첨부한 참고 이미지의 여섯 캐릭터(박사, 조수, 초파리 연구원, 주판봇, 인턴 시아, 인턴 모아)를 같은 그림체 · 같은 외형으로, 여섯 모두 등장
- 앞줄에 검은 실루엣 방청객 셋(X1 · X2 · X3)
- 그림 안에 글자 · 숫자 · 로고를 넣지 말 것
아래 영어 프롬프트를 그대로 써 줘.

Website top cover illustration, wide 16:9, drawn directly at 1600px or wider.
Art style: high-resolution 16-bit RPG style pixel art with small, dense pixels (faces, hands and props finely detailed), bold dark outline, 2-3 tone shading, small highlights; match the attached reference images exactly.
Background: pure white or very light, bright daytime laboratory mood, soft natural sunlight through large windows, clean white walls, light lavender, mint and pink accents.
Scene: a bright lab where a framed photo on an easel is cut into a grid of tiles; the tiles float over a slim glowing glass bridge and become a neat row of cards entering a big rounded machine with a soft glowing core; a small printing press beside it outputs a stack of cards.
All six characters together:
  chibi scientist, thin teal rectangular glasses, spiky black hair with one white streak, small ponytail at the back, white lab coat over black vest and tie, center back, pointing at the thin glass bridge with a pointer;
  girl researcher, long pink hair with two round buns and a navy streak, blue eyes, white lab coat over lavender hoodie, jeans, carrying a tray of glowing photo tiles toward the bridge;
  anthropomorphic fruit fly researcher, black body, big red compound eyes, blue helmet with a gold stripe and pink and blue cables, white lab coat over a black vest, black gloves, transparent wings, on the left facing right, holding a magnifier over two loose tiles (a strawberry tile and a yogurt cup tile), skeptical;
  boxy beige retro CRT-monitor robot, dark green screen face with mint pixel eyes and mouth, short antenna topped with a red-brown abacus bead, gray segmented arms, two small tank treads, holding a wooden abacus, on the right facing left, raising its abacus proudly next to a blank scoreboard;
  calm girl maid intern, long straight jet-black hair with side-swept bangs, gray eyes, small silver drop earrings, charcoal-black long-sleeved maid dress, large gray bow, long white frilled apron, front left, lining up word cards into one neat row;
  gentle girl maid intern, long ash-beige wavy hair, white frilled maid headband with a ribbon over the left ear, amber-brown eyes, red and navy plaid bow tie, camel knit cardigan, white frilled apron, black skirt, front right, feeding blank cards into a small printing press and smiling;
  plus three small mysterious silhouette audience members sitting in the front row: one with a pink ribbon (X1), one wearing a beret and teal glasses (X2), one with cat ears and yellow bells (X3); all pure black silhouettes with tiny cute faces.
Visual metaphor of the topic: a photo frame on an easel being sliced into a glowing grid of small square tiles that float across a thin glass bridge and turn into a row of word cards entering a large friendly brain-shaped machine; a printing press stamping many question-and-answer cards.
Composition: keep every face and hand inside the central safe area (12% margin left and right, 10% top, 18% bottom); keep the bottom-left corner plain, bright and simple.
Mood: curious, friendly rivalry, the moment before the result.
No text, no letters, no numbers, no logos, no weapons, no real brands.
```

**고칠 때 (같은 대화에서):** `Same characters, same pixel art style and composition. Change only: {고칠 점}. Still no text.`
