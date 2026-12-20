# 외국어판 표지(index.xx.html) 6개에 별관 · 발표장을 넣는 1회용 스크립트. 저장소 루트에서 실행. 새 발표를 더할 땐 factory.TALKS와 아래 t 목록을 함께 늘린다.
# 이미 별관이 들어간 표지를 다시 그릴 땐 hall_patch.py 를 쓴다 (t 항목의 넷째 값 = 큰 단추 이름, 없으면 open).
import sys, os; sys.path.insert(0,'tools/lab_build')
import factory
T = {
 'en': dict(nav='Talks', btn='Annex · Talks →', lt='Annex · Talks', ls='%d study session materials actually presented', eye='ANNEX · Talks hall',
   h='Slides actually presented at the study', p='The annex next to the factory. Apart from the explainer pages, it gathers the <b>slides Ahn Sangsun put on screen and presented at the study sessions</b>, together with the side sheets and practice pages shown with them, in presentation order. Slides are in Korean; use ← → to move.',
   wk='Week %d', kind={'교재':'Textbook','논문':'Paper'}, open='Open slides', sim='“Make the character dance” GPU simulator', read='Explainer page ↗',
   t=[('Ch. 2 §2.3–2.5','Find the bottleneck — where does the AI factory get stuck?','Finding bottlenecks through the balance of speed, quality and cost. 46 main + 17 appendix slides, with a review of §2.1–2.2.'),
      ('Ch. 6 Modalities','Multi-product line · easy slides','Vision-language models, embeddings, speech recognition, speech synthesis, image and video generation — with live dashboards.'),
      ('Ch. 6 side sheet · Embeddings', 'Side sheet · Shrinking embeddings with Haru Matryoshka', 'Shrink a Haru picture from 1,024 → 256 → 64 → 16 points to see Matryoshka embeddings — opening dolls, heat maps, a coordinate plane and real word vectors.', 'Open side sheet'),
      ('AgentDojo (NeurIPS 2024)','AgentDojo · easy slides — text written by others is not a command','Does a tool-using AI fall for hidden commands in other people\'s text? Three scores and four defenses on live dashboards.'),
      ('AgentDojo practice dojo', 'AgentDojo practice dojo — fool the AI with hidden commands, then block them', 'White text in a report, trap phrases in homework, special ink on exam sheets, signed mail — run the AI assistant 100 times, then switch on defenses.', 'Open practice dojo')]),
 'zh': dict(nav='报告厅', btn='附楼 · 报告厅 →', lt='附楼 · 报告厅', ls='学习会上实际报告过的资料 %d 份', eye='ANNEX · 附楼报告厅',
   h='学习会实际报告资料', p='工厂旁边的附楼。与阅读用的讲解页面分开，这里收录<b>安相善在学习会当天投屏并亲自报告的幻灯片</b>以及一同展示的附页 · 练习页面，按报告顺序排列。幻灯片为韩语，用 ← → 翻页。',
   wk='第%d周', kind={'教材':'教材','교재':'教材','논문':'论文'}, open='打开幻灯片', sim='“让角色跳舞” GPU 模拟器', read='讲解页面 ↗',
   t=[('第2章 2.3–2.5','找出瓶颈 — AI 工厂卡在哪里','从速度、质量、成本的平衡看瓶颈。正文 46 张 + 附录 17 张，含 2.1–2.2 复习。'),
      ('第6章 输入输出类型','多品种生产线 · 简明幻灯片','视觉语言模型、嵌入、语音识别、语音合成、图像与视频生成，用可操作的仪表盘展示。'),
      ('第6章 附页 · 嵌入', '附页 · 用 Haru 套娃看嵌入压缩', '把 Haru 的画从 1,024 → 256 → 64 → 16 个点逐步缩小，看懂套娃（Matryoshka）嵌入 — 开套娃、热力图、坐标平面、真实词向量。', '打开附页'),
      ('AgentDojo (NeurIPS 2024)','AgentDojo · 简明幻灯片 — 别人写的文字不是命令','使用工具的 AI 会不会被他人文字里的隐藏命令骗到？用仪表盘看三个分数和四种防御。'),
      ('AgentDojo 练习道场', 'AgentDojo 练习道场 — 用隐藏命令骗 AI，再把它挡住', '报告里的白色文字、作业里的陷阱语句、试卷上的特殊墨水、签名邮件 — 让 AI 助手跑 100 次，再打开防御。', '打开练习道场')]),
 'ja': dict(nav='発表ホール', btn='別館 · 発表ホール →', lt='別館 · 発表ホール', ls='勉強会で実際に発表した資料 %d 本', eye='ANNEX · 別館 発表ホール',
   h='勉強会の実際の発表資料', p='工場の隣の別館です。読むための解説ページとは別に、<b>アン・サンソンが勉強会当日に画面に映して自ら発表したスライド</b>と、一緒に映した別紙・練習ページを発表順に集めました。スライドは韓国語で、← → でめくります。',
   wk='第%d週', kind={'교재':'教科書','논문':'論文'}, open='スライドを開く', sim='「キャラクター踊って」GPU シミュレーター', read='解説ページ ↗',
   t=[('2章 2.3–2.5','ボトルネックを探せ — AI 工場はどこで詰まるのか','速度・品質・コストのバランスから見るボトルネック探し。本編 46 枚 + 付録 17 枚、2.1–2.2 の復習付き。'),
      ('6章 入出力の種類','多品種ライン · やさしいスライド','画像を読むモデル（VLM）・埋め込み・音声認識・音声合成・画像・動画生成を動くダッシュボードで。'),
      ('6章 別紙 · 埋め込み', '別紙 · ハルのマトリョーシカで見る埋め込みの縮小', 'ハルの絵を点 1,024 → 256 → 64 → 16 個へ縮めながら見るマトリョーシカ埋め込み — 人形を開く・ヒートマップ・座標平面・実際の単語ベクトル。', '別紙を開く'),
      ('AgentDojo (NeurIPS 2024)','AgentDojo · やさしいスライド — 他人が書いた文は命令ではない','道具を使う AI が他人の文に隠れた命令にだまされるか、三つのスコアと四つの防御をダッシュボードで。'),
      ('AgentDojo 練習道場', 'AgentDojo 練習道場 — 隠れた命令で AI をだまし、防いでみる', 'レポートの白い文字・課題のわな文句・試験用紙の特殊インク・署名付きメールで AI 秘書を 100 回動かし、防御をオンにしてみます。', '練習道場を開く')]),
 'uz': dict(nav='Ma\'ruzalar', btn='Ilova bino · Ma\'ruzalar →', lt='Ilova bino · Ma\'ruzalar', ls='Studiyada haqiqatda taqdim etilgan %d ta material', eye='ANNEX · Ma\'ruzalar zali',
   h='Studiyada haqiqatda taqdim etilgan materiallar', p="Zavod yonidagi ilova bino. O'qish uchun sharh sahifalaridan alohida, bu yerda <b>An Sangson studiya kunida ekranga chiqarib o'zi taqdim etgan slaydlar</b> va ular bilan birga ko'rsatilgan ilova varaq · mashq sahifalari taqdimot tartibida jamlangan. Slaydlar koreys tilida; ← → bilan varaqlang.",
   wk='%d-hafta', kind={'교재':'Darslik','논문':'Maqola'}, open='Slaydlarni ochish', sim='“Qahramon raqsga tushsin” GPU simulyatori', read='Sharh sahifasi ↗',
   t=[('2-bob 2.3–2.5','Tor joyni toping — AI zavodi qayerda tiqilib qoladi?','Tezlik, sifat va xarajat muvozanati orqali tor joyni topish. 46 asosiy + 17 ilova slayd, 2.1–2.2 takrori bilan.'),
      ('6-bob Kirish-chiqish turlari','Ko\'p mahsulotli liniya · oson slaydlar','Rasm o\'qiydigan modellar, embedding, nutqni tanish, nutq sintezi, rasm va video yaratish — jonli panellar bilan.'),
      ('6-bob ilova varaq · Embedding', 'Ilova varaq · Haru matryoshkasi bilan embeddingni kichraytirish', "Haru rasmini 1 024 → 256 → 64 → 16 nuqtagacha kichraytirib, matryoshka embeddingni ko'ramiz — qo'g'irchoqni ochish, issiqlik xaritasi, koordinata tekisligi, haqiqiy so'z vektorlari.", 'Ilova varaqni ochish'),
      ('AgentDojo (NeurIPS 2024)','AgentDojo · oson slaydlar — boshqalar yozgan matn buyruq emas','Asbob ishlatadigan AI boshqalar matnidagi yashirin buyruqqa aldanadimi? Uch ball va to\'rt himoya jonli panelda.'),
      ('AgentDojo mashq zali', "AgentDojo mashq zali — yashirin buyruq bilan AIni aldab, so'ng to'sib ko'ring", "Hisobotdagi oq matn, topshiriqdagi tuzoq ibora, imtihon varag'idagi maxsus siyoh, imzolangan xat — AI yordamchini 100 marta ishga tushirib, himoyani yoqing.", 'Mashq zalini ochish')]),
 'ru': dict(nav='Доклады', btn='Пристройка · Доклады →', lt='Пристройка · Доклады', ls='Материалы, реально показанные на занятиях: %d', eye='ANNEX · Зал докладов',
   h='Материалы реальных докладов на занятиях', p='Пристройка рядом с фабрикой. Отдельно от страниц-разборов здесь собраны <b>слайды, которые Ан Сансон сам показывал и докладывал на занятиях</b>, а также показанные вместе с ними вкладыши и тренировочные страницы, в порядке выступлений. Слайды на корейском; листайте ← →.',
   wk='Неделя %d', kind={'교재':'Учебник','논문':'Статья'}, open='Открыть слайды', sim='GPU-симулятор «Персонаж, танцуй»', read='Страница-разбор ↗',
   t=[('Гл. 2, 2.3–2.5','Найди узкое место — где застревает AI-фабрика?','Поиск узких мест через баланс скорости, качества и стоимости. 46 основных + 17 слайдов приложения, с повторением 2.1–2.2.'),
      ('Гл. 6 Модальности','Многопродуктовая линия · простые слайды','Модели, читающие картинки, эмбеддинги, распознавание и синтез речи, генерация изображений и видео — на живых панелях.'),
      ('Гл. 6, вкладыш · Эмбеддинги', 'Вкладыш · Сжатие эмбеддингов на матрёшке Хару', 'Уменьшаем рисунок Хару с 1 024 → 256 → 64 → 16 точек и видим матрёшечные эмбеддинги — открываем куклы, тепловая карта, координатная плоскость, настоящие векторы слов.', 'Открыть вкладыш'),
      ('AgentDojo (NeurIPS 2024)','AgentDojo · простые слайды — чужой текст не команда','Поддаётся ли AI с инструментами скрытым командам в чужом тексте? Три оценки и четыре защиты на живых панелях.'),
      ('Тренировочный зал AgentDojo', 'Тренировочный зал AgentDojo — обмани AI скрытыми командами, затем защитись', 'Белый текст в отчёте, ловушки в задании, особые чернила на экзаменационном листе, подписанное письмо — запустите AI-ассистента 100 раз и включите защиту.', 'Открыть тренировочный зал')]),
 'vi': dict(nav='Hội trường', btn='Nhà phụ · Hội trường →', lt='Nhà phụ · Hội trường', ls='%d tài liệu đã trình bày thật tại buổi học', eye='ANNEX · Hội trường nhà phụ',
   h='Tài liệu trình bày thật tại buổi học', p='Nhà phụ cạnh nhà máy. Tách khỏi các trang giải thích để đọc, nơi đây gom <b>những bộ slide Ahn Sangsun chiếu lên màn hình và tự trình bày trong buổi học</b> cùng các tờ phụ · trang luyện tập chiếu kèm, theo thứ tự trình bày. Slide bằng tiếng Hàn; dùng ← → để chuyển.',
   wk='Tuần %d', kind={'교재':'Giáo trình','논문':'Bài báo'}, open='Mở slide', sim='Trình mô phỏng GPU “Nhân vật nhảy đi”', read='Trang giải thích ↗',
   t=[('Chương 2, 2.3–2.5','Tìm nút thắt — nhà máy AI bị tắc ở đâu?','Tìm nút thắt qua cân bằng tốc độ, chất lượng và chi phí. 46 slide chính + 17 slide phụ lục, có ôn lại 2.1–2.2.'),
      ('Chương 6 Các loại đầu vào/ra','Dây chuyền đa sản phẩm · slide dễ hiểu','Mô hình đọc ảnh, embedding, nhận dạng giọng nói, tổng hợp giọng nói, tạo ảnh và video — với bảng điều khiển động.'),
      ('Chương 6, tờ phụ · Embedding', 'Tờ phụ · Thu nhỏ embedding bằng búp bê matryoshka của Haru', 'Thu nhỏ bức tranh Haru từ 1.024 → 256 → 64 → 16 điểm để hiểu embedding matryoshka — mở búp bê, bản đồ nhiệt, mặt phẳng tọa độ, vector từ thật.', 'Mở tờ phụ'),
      ('AgentDojo (NeurIPS 2024)','AgentDojo · slide dễ hiểu — chữ người khác viết không phải mệnh lệnh','AI dùng công cụ có bị lừa bởi lệnh ẩn trong chữ người khác viết không? Ba điểm số và bốn cách phòng thủ trên bảng điều khiển.'),
      ('Võ đường luyện tập AgentDojo', 'Võ đường luyện tập AgentDojo — lừa AI bằng lệnh ẩn, rồi chặn lại', 'Chữ trắng trong báo cáo, câu bẫy trong bài tập, mực đặc biệt trên đề thi, thư có chữ ký — chạy trợ lý AI 100 lần rồi bật phòng thủ.', 'Mở võ đường luyện tập')]),
}
css=open('tools/lab_build/factory.css',encoding='utf-8').read().split('/* 별관 · 발표장 */')[1].strip()
for l,d in T.items():
    p='index.%s.html'%l; s=open(p,encoding='utf-8').read()
    cards=''
    for t,(rg,ti,de) in zip(factory.TALKS,d['t']):
        rd=t['read']+('index.%s.html'%l if os.path.exists(t['read']+'index.%s.html'%l) else '')
        links=''.join('<a class="%s" href="%s">%s</a>'%('main' if k==0 else 'sub',u,d['open'] if k==0 else d['sim']) for k,(lb,u) in enumerate(t['links']))
        cards+='<article class="gf-talk" style="--c:%s"><p class="gf-talk-tag"><b>%s</b> %s · %s</p><h4>%s</h4><p>%s</p><div class="gf-talk-go">%s<a class="sub" href="%s">%s</a></div></article>'%(t['col'],d['wk']%t['week'],d['kind'][t['kind']],rg,ti,de,links,rd,d['read'])
    hall='<div class="gf-hallw"><div class="gf-hall" id="talks" aria-label="%s"><div class="gf-hall-head"><p class="gf-eye">%s</p><h3>%s</h3><p>%s</p></div><div class="gf-hall-row">%s</div></div></div>'%(d['lt'],d['eye'],d['h'],d['p'],cards)
    def rep(a,b):
        global s
        assert s.count(a)==1,(l,a[:50]); s=s.replace(a,b)
    import re
    m=re.search(r'<a class="l" href="#weeks">[^<]*</a>',s); rep(m.group(0),m.group(0)+'<a class="l" href="#talks">%s</a>'%d['nav'])
    m=re.search(r'<button type="button" class="gf-bt" id="gf-all">[^<]*</button>',s); rep(m.group(0),m.group(0)+'<a class="gf-bt gf-bt-hall" href="#talks">%s</a>'%d['btn'])
    rep('</p></div></div><div class="gf-lift"','</p></div></div><a class="gf-hall-link" href="#talks"><b>%s</b><span>%s</span><i>→</i></a><div class="gf-lift"'%(d['lt'],d['ls']%len(factory.TALKS)))
    rep('</aside></div><div class="gf-ctl" id="ctl">','</aside></div>'+hall+'<div class="gf-ctl" id="ctl">')
    i=s.index('</style><section class="gf gf-building"'); s=s[:i]+css+s[i:]
    open(p,'w',encoding='utf-8').write(s); print(l,'ok')
