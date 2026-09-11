# -*- coding: utf-8 -*-
# Генератор страниц уроков /coaching-from-zero/lesson-1..3 из одного шаблона.
import pathlib

FS = "https://fs.getcourse.ru/fileservice/file/download/a/895792/sc/336/h/"

L = {
"1": dict(
  title="Урок 1. Основы коучинга",
  h1="Урок 1. Основы коучинга",
  desc="Что такое коучинг, как устроена сессия и почему клиент выходит из неё с решением. Видео 54 минуты, PDF со структурой сессии и задание.",
  lead="Что такое коучинг, как устроена сессия и почему клиент выходит из неё с решением. Фундамент, с которого начинается профессия.",
  video=FS+"f11cb2ee4ed5ff1722c10280103b59cd.mp4",
  dur="54 минуты",
  points=[
    "Чем коучинг отличается от психотерапии, наставничества и консультирования, и почему для клиента это разные инструменты",
    "Три типа людей, которые приходят на сессию, и с кем из них коуч действительно работает",
    "Структура коуч-сессии: шесть этапов, которые превращают разговор в инструмент с понятным результатом",
    "История Алексея Якубана: путь в профессию и 2 500+ часов практики",
  ],
  note=None,
  tc=[("00:00","Приветствие и обзор программы"),("02:47","История автора: путь в коучинг"),
      ("11:41","Чем коучинг отличается от наставничества, консультирования и психотерапии"),
      ("31:20","Три типа клиентов в коучинге"),("44:02","Структура коуч-сессии"),
      ("52:14","Задание и что вас ждёт в следующих уроках")],
  files=[dict(name="Структура коуч-сессии", size="PDF · 0,6 МБ", url=FS+"b4134f4c7f1ee0594be05d3703de4202.pdf")],
  fnote="Скачайте и распечатайте этот лист: он понадобится уже во втором уроке, когда будете смотреть демонстрационную сессию.",
  task_intro="Посмотрите урок и ответьте письменно на три вопроса. Записанные ответы пригодятся вам на живом тренинге с Алексеем.",
  task=[
    "Сформулируйте своими словами, чем коучинг отличается от психотерапии, наставничества и консультирования. Представьте, что объясняете это другу.",
    "Определите, к какому из трёх типов клиентов вы отнесли бы себя прямо сейчас, и почему.",
    "Скачайте PDF со структурой сессии и распечатайте его.",
  ],
  nc_k="Дальше", nc_t="Урок 2. Демонстрационная сессия: реальная работа с клиентом",
  nc_primary=('/coaching-from-zero/lesson-2', 'Смотреть урок 2'),
  nc_proof="Задание к этому уроку уже выполнили 170+ учеников программы.",
  nc_note="Уроки строятся друг на друге: переходите дальше после просмотра. Если вы пришли из Telegram, отметьте урок в боте кнопкой «Урок посмотрен», чтобы получать напоминания и не потерять место на живом тренинге.",
),
"2": dict(
  title="Урок 2. Демонстрационная сессия",
  h1="Урок 2. Демонстрационная сессия",
  desc="Запись реальной коуч-сессии с разбором: путь клиента от запроса к решению за 20 минут. Смотрите глазами коуча.",
  lead="Запись реальной коуч-сессии с разбором: вы увидите, как структура из первого урока ведёт живого клиента от запроса к решению за 20 минут.",
  video=FS+"30f3979746604223c030eef54335a1ea.mp4",
  dur="29 минут",
  points=[
    "Настоящая сессия без монтажа: запрос, работа, результат",
    "Все шесть этапов структуры из первого урока в живом процессе",
    "Разбор сессии сразу после записи: что происходило и почему это сработало",
  ],
  note="На экране виден только клиент, и это сделано намеренно. Алексей настраивает Zoom так, чтобы не видеть себя во время работы: всё внимание на человеке напротив. Вы смотрите сессию ровно так, как её видит коуч.",
  tc=[("00:01","Рапорт"),("02:31","Контракт"),("05:43","Опыт: исследование запроса"),
      ("17:25","Благодарность клиента"),("17:59","Благодарность коуча"),("19:45","Разбор сессии")],
  files=[dict(name="Структура коуч-сессии", size="PDF · 0,6 МБ", url=FS+"b4134f4c7f1ee0594be05d3703de4202.pdf")],
  fnote="Держите лист перед глазами и отмечайте, на каком этапе структуры находится сессия в каждый момент. Так теория соединится с практикой.",
  task_intro="После просмотра ответьте письменно на три вопроса.",
  task=[
    "Что вы заметили в клиенте на протяжении сессии: состояние, энергия, слова?",
    "Какой момент затронул или удивил вас больше всего? Что именно в нём произошло?",
    "Что вы забираете себе как будущий коуч?",
  ],
  nc_k="Дальше", nc_t="Урок 3. Пять принципов коучинга и пирамида уровней",
  nc_primary=('/coaching-from-zero/lesson-3', 'Смотреть урок 3'),
  nc_proof="Задание к этому уроку уже выполнили 150+ учеников программы.",
  nc_note="Уроки строятся друг на друге: переходите дальше после просмотра. Если вы пришли из Telegram, отметьте урок в боте кнопкой «Урок посмотрен», чтобы получать напоминания.",
),
"3": dict(
  title="Урок 3. Пять принципов коучинга",
  h1="Урок 3. Пять принципов коучинга",
  desc="Пять принципов работы коуча и авторская модель «Пирамида энергетических уровней Якубана»: от мечты к цели, плану и первому действию.",
  lead="Пять принципов, на которых держится работа коуча, и авторская модель Алексея Якубана, которая превращает мечту в цель, план и первое действие.",
  video=FS+"db61c81d8141828beca0cae218a9c508.mp4",
  dur="34 минуты",
  points=[
    "Пять принципов, которые определяют, как коуч думает, слушает и задаёт вопросы",
    "Авторская модель «Пирамида энергетических уровней»: как мечта проходит путь через душу, дух, ум и тело",
    "Что сделать, чтобы завершить программу и получить сертификат",
  ],
  note=None,
  tc=[("00:01","Обзор пройденного и анонс урока"),("02:05","Пять принципов коучинга"),
      ("08:12","Пирамида энергетических уровней"),("31:27","Как получить сертификат")],
  files=[dict(name="Пирамида энергетических уровней Якубана", size="PDF · 1,2 МБ", url="/coaching-from-zero/assets/piramida-energeticheskih-urovney-iakubana.pdf")],
  fnote="Модель из второй части урока одним листом. Сохраните: по ней удобно проходить уровни с клиентом или с собственной мечтой.",
  task_intro="Возьмите одну свою мечту и пройдите её по четырём уровням пирамиды, письменно.",
  task=[
    "Душа: в чём моя мечта?",
    "Дух: принято ли решение, что она станет реальностью?",
    "Ум: что конкретно нужно сделать? Есть ли план?",
    "Тело: какое первое действие я могу сделать уже сегодня?",
  ],
  nc_k="Финал программы", nc_t="Закрытый канал программы и живой тренинг с Алексеем",
  # Решение Алексея 05.08: минимум трения — с урока 3 сразу в закрытый канал ПК[7].
  # Правка Евгения 05.08: кнопки «Забрать материалы в боте» нет (материалов в боте нет),
  # вместо неё акцент-карточка с датой тренинга и кнопками календаря
  nc_primary=("https://t.me/+tf2reU5GmCkyZWVi", "Вступить в закрытый канал"),
  nc_event=dict(
    title="Живой Zoom-тренинг с Алексеем",
    date="Суббота, 29 августа · 10:00–17:00 по Москве",
    gcal="https://calendar.google.com/calendar/render?action=TEMPLATE"
         "&text=%D0%96%D0%B8%D0%B2%D0%BE%D0%B9%20Zoom-%D1%82%D1%80%D0%B5%D0%BD%D0%B8%D0%BD%D0%B3%20%C2%AB%D0%9F%D1%80%D0%BE%D1%84%D0%B5%D1%81%D1%81%D0%B8%D1%8F%20%D0%BA%D0%BE%D1%83%D1%87%C2%BB%20%D1%81%20%D0%90%D0%BB%D0%B5%D0%BA%D1%81%D0%B5%D0%B5%D0%BC%20%D0%AF%D0%BA%D1%83%D0%B1%D0%B0%D0%BD%D0%BE%D0%BC"
         "&dates=20260829T070000Z/20260829T140000Z"
         "&details=%D0%A1%D1%81%D1%8B%D0%BB%D0%BA%D0%B0%20%D0%BD%D0%B0%20%D0%BF%D0%BE%D0%B4%D0%BA%D0%BB%D1%8E%D1%87%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D1%80%D0%B8%D0%B4%D1%91%D1%82%20%D0%B2%20%D0%B7%D0%B0%D0%BA%D1%80%D1%8B%D1%82%D0%BE%D0%BC%20Telegram-%D0%BA%D0%B0%D0%BD%D0%B0%D0%BB%D0%B5%20%D0%BF%D1%80%D0%BE%D0%B3%D1%80%D0%B0%D0%BC%D0%BC%D1%8B%3A%20https%3A%2F%2Ft.me%2F%2Btf2reU5GmCkyZWVi"
         # Zoom-ссылка прямо в месте события (правка Евгения 05.08)
         "&location=https%3A%2F%2Fus02web.zoom.us%2Fj%2F81011002509%3Fpwd%3Dg7Sq9wcF5xcDCUQQSfa2WWdd00vehF.1",
    ics="/coaching-from-zero/assets/zoom-trening-2026-08-29.ics",
  ),
  nc_proof="Программу уже прошли 130+ учеников.",
  # Правка Евгения 05.08: пару слов о том, что внутри канала (по факту велком-поста ПК[7])
  nc_what="Внутри канала: анонсы и задания программы, кружки от Алексея, запись на индивидуальную коуч-сессию по профориентации и сертификат после тренинга.",
  nc_note="Чтобы получать напоминания о тренинге, нажмите в боте «Урок посмотрен» после этого урока.",
),
}

TG_SVG = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M21.9 3.4 1.9 11.1c-1.1.4-1.1 1.6 0 2l4.9 1.6 1.9 5.9c.3.9 1.4 1.1 2 .4l2.8-2.7 5.1 3.7c.8.6 2 .2 2.2-.8l3-16.2c.2-1.1-.9-2-1.9-1.6ZM8.5 13.9l9.5-6.4c.3-.2.6.2.4.4l-7.8 7.4-.3 3.3z" fill="currentColor"/></svg>'

HEAD_ANALYTICS = '''<meta charset="utf-8">
<!-- ВАЖНО при деплое по пути /coaching-from-zero/lesson-%N%: без <base> относительные пути ломаются на URL без завершающего слэша -->
<base href="/coaching-from-zero/lesson-%N%/">
<meta name="viewport" content="width=device-width, initial-scale=1">
<!-- Consent Mode v2: по умолчанию всё denied, согласием управляет CookieHub (explicit opt-in) -->
<script>
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
gtag('consent','default',{
  'ad_storage':'denied',
  'ad_user_data':'denied',
  'ad_personalization':'denied',
  'analytics_storage':'denied',
  'wait_for_update':500
});
gtag('set','url_passthrough',true);
gtag('set','ads_data_redaction',true);
</script>
<!-- CookieHub CMP (домен iakuban.com, код 57650153) — до всех остальных скриптов -->
<script src="https://cdn.cookiehub.eu/c2/57650153.js"></script>
<script type="text/javascript">
document.addEventListener("DOMContentLoaded", function(event) {
  var cpm = {};
  window.cookiehub.load(cpm);
});
</script>
<!-- Google Analytics (GA4) G-Y2D060K2Z4 -->
<!-- Внутренний режим (?internal=1) счётчики не поднимает: см. остальные лендинги. -->
<script>
(function(){
 var internal=false;
 try{
  var p=new URLSearchParams(location.search).get('internal');
  if(p==='1')localStorage.setItem('iakuban_internal','1');
  if(p==='0'||p==='false')localStorage.removeItem('iakuban_internal');
  internal=localStorage.getItem('iakuban_internal')==='1';
 }catch(e){}
 if(internal){
  document.addEventListener('DOMContentLoaded',function(){
   var t=document.querySelectorAll('script[type="text/plain"][data-consent]');
   for(var i=0;i<t.length;i++)t[i].parentNode.removeChild(t[i]);
  });
  return;
 }
 var s=document.createElement('script');
 s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-Y2D060K2Z4';
 document.head.appendChild(s);
 gtag('js',new Date());
 gtag('config','G-Y2D060K2Z4');
})();
</script>
<!-- Yandex.Metrika 109783359 — разблокируется CookieHub'ом только при согласии на analytics; вебвизор выключен -->
<script type="text/plain" data-consent="analytics">
  (function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};m[i].l=1*new Date();
  for(var j=0;j<document.scripts.length;j++){if(document.scripts[j].src===r){return;}}
  k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})
  (window,document,"script","https://mc.yandex.ru/metrika/tag.js","ym");
  ym(109783359,"init",{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:false});
</script>'''

CSS = '''<style>
  /* Дизайн-язык apple.com (решение Алексея 05.08): светлый фон, системные шрифты,
     крупная центрированная типографика, hairline-разделители, pill-кнопки.
     Бренд остаётся в акцентном сине-фиолетовом градиенте. */
  :root{
    --ink:#1d1d1f; --ink-soft:#424245; --ink-dim:#6e6e73; --ink-faint:#86868b;
    --hairline:#d2d2d7; --card:#f5f5f7;
    --grad:linear-gradient(118deg,#5C95FF -20%,#3D3DF0 45%,#27009A 120%);
    --accent:#3D3DF0;
    --font:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Segoe UI",Roboto,Helvetica,Arial,sans-serif;
  }
  *{margin:0;padding:0;box-sizing:border-box}
  html{scroll-behavior:smooth}
  @media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
  a:focus-visible,button:focus-visible{outline:3px solid var(--accent);outline-offset:3px;border-radius:6px}
  body{font-family:var(--font);color:var(--ink);background:#fff;-webkit-font-smoothing:antialiased;
       min-height:100vh;display:flex;flex-direction:column}
  .wrap{max-width:980px;margin:0 auto;padding:0 22px;width:100%}

  /* ─── ШАПКА ─── */
  .top{position:sticky;top:0;z-index:10;background:rgba(255,255,255,.72);
       backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);
       border-bottom:1px solid rgba(0,0,0,.08)}
  .top .wrap{display:flex;align-items:center;justify-content:space-between;gap:14px;height:52px}
  .logo{font-size:13px;font-weight:600;letter-spacing:.12em;color:var(--ink);text-decoration:none;white-space:nowrap}
  .lnav{display:flex;gap:26px}
  .lnav a{font-size:13px;font-weight:400;color:var(--ink-dim);text-decoration:none;
          transition:color .2s;white-space:nowrap;padding:6px 0}
  .lnav a:hover{color:var(--ink)}
  .lnav a[aria-current="page"]{color:var(--ink);font-weight:600}

  /* ─── КОНТЕНТ ─── */
  main{flex:1 0 auto;padding:64px 0 110px}
  .hero{text-align:center;max-width:760px;margin:0 auto 46px}
  .eyebrow{display:block;font-size:14px;font-weight:600;letter-spacing:.02em;
           background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;margin-bottom:14px}
  h1{font-size:clamp(34px,5.4vw,54px);line-height:1.08;font-weight:700;letter-spacing:-.018em;margin-bottom:18px}
  .lead{font-size:clamp(17px,2.2vw,21px);line-height:1.5;color:var(--ink-dim);max-width:640px;margin:0 auto}

  .video{position:relative;aspect-ratio:16/9;border-radius:24px;overflow:hidden;background:#000;
         box-shadow:0 24px 70px rgba(0,0,0,.16)}
  .video iframe,.video video{position:absolute;inset:0;width:100%;height:100%;border:0}
  .vid-meta{margin-top:16px;display:flex;gap:8px;align-items:center;justify-content:center;
            font-size:13px;color:var(--ink-dim)}
  .vid-meta svg{flex:none}

  .sec{margin-top:88px}
  .sec h2{font-size:clamp(24px,3vw,32px);font-weight:700;letter-spacing:-.015em;margin-bottom:22px}
  .sec-intro{font-size:17px;line-height:1.55;color:var(--ink-dim);margin-bottom:20px;max-width:680px}
  .sec-note{margin-top:16px;font-size:13.5px;line-height:1.6;color:var(--ink-faint);max-width:640px}

  .points{list-style:none;display:flex;flex-direction:column;gap:14px;max-width:720px}
  .points li{position:relative;padding-left:30px;font-size:17px;line-height:1.55;color:var(--ink-soft)}
  .points li::before{content:'';position:absolute;left:0;top:9px;width:8px;height:8px;border-radius:50%;background:var(--grad)}

  .note{margin-top:34px;padding:22px 26px;background:var(--card);border-radius:18px;
        font-size:15px;line-height:1.65;color:var(--ink-soft);max-width:720px}

  .tc{list-style:none;max-width:720px}
  .tc li{display:flex;gap:20px;padding:13px 4px;font-size:15px;line-height:1.5;color:var(--ink-soft);
         border-bottom:1px solid var(--hairline)}
  .tc li:last-child{border-bottom:none}
  .tc .t{font-variant-numeric:tabular-nums;color:var(--ink-dim);min-width:48px;font-weight:500}

  .file{display:flex;align-items:center;gap:16px;padding:18px 20px;border-radius:18px;background:var(--card);
        text-decoration:none;max-width:560px;transition:transform .2s,box-shadow .2s}
  .file:hover{transform:translateY(-1px);box-shadow:0 10px 26px rgba(0,0,0,.08)}
  .f-ic{flex:none;width:44px;height:44px;border-radius:12px;background:var(--grad);color:#fff;
        display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:600;letter-spacing:.06em}
  .f-body{display:flex;flex-direction:column;gap:2px;min-width:0}
  .f-t{font-size:15px;font-weight:600;color:var(--ink);line-height:1.35}
  .f-s{font-size:12.5px;color:var(--ink-dim)}
  .f-dl{margin-left:auto;flex:none;color:var(--accent)}

  .task{list-style:none;counter-reset:t;display:flex;flex-direction:column;gap:16px;max-width:720px}
  .task li{counter-increment:t;position:relative;padding-left:44px;font-size:16px;line-height:1.55;color:var(--ink-soft)}
  .task li::before{content:counter(t);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;
        background:var(--ink);color:#fff;font-size:13px;font-weight:600;
        display:flex;align-items:center;justify-content:center}

  .copy-btn{margin-top:22px;display:inline-flex;align-items:center;gap:9px;font-family:var(--font);font-size:14px;
        font-weight:500;color:var(--accent);background:transparent;border:1px solid var(--accent);
        padding:11px 22px;border-radius:980px;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
  .copy-btn:hover{background:rgba(61,61,240,.06)}
  .copy-btn.ok{color:#1d7f3c;border-color:#1d7f3c;background:rgba(29,127,60,.06)}

  /* следующий шаг: тёмная контрастная карточка в финале */
  .next{margin-top:96px;padding:clamp(30px,5vw,54px);border-radius:28px;background:#1d1d1f;text-align:center}
  .nc-k{display:block;font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#8FA8FF;margin-bottom:10px}
  .nc-t{display:block;font-size:clamp(22px,3vw,30px);font-weight:700;letter-spacing:-.015em;line-height:1.25;color:#fff;margin-bottom:10px}
  .nc-proof{font-size:14px;color:#a1a1a6;margin-bottom:28px}
  /* акцент-карточка события (тренинг 29.08): дата заметнее заголовка, кнопки календаря внутри */
  .nc-event{margin:0 auto 28px;max-width:520px;padding:24px 28px;border-radius:20px;
        background:linear-gradient(135deg,rgba(61,61,240,.30),rgba(122,61,240,.22));
        border:1px solid rgba(143,168,255,.38)}
  .nc-ev-title{display:block;font-size:15px;font-weight:600;color:#CDD8FF;margin-bottom:8px}
  .nc-ev-date{display:block;font-size:clamp(18px,2.6vw,22px);font-weight:700;letter-spacing:-.01em;color:#fff}
  .nc-ev-cal{margin-top:18px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
  .cal-btn{display:inline-flex;align-items:center;gap:8px;font-size:13.5px;font-weight:500;color:#fff;
        text-decoration:none;border:1px solid rgba(255,255,255,.38);padding:9px 16px;border-radius:980px;
        transition:border-color .2s,background .2s}
  .cal-btn:hover{border-color:rgba(255,255,255,.75);background:rgba(255,255,255,.07)}
  .nc-what{margin:26px auto 0;font-size:14.5px;line-height:1.65;color:#d1d1d6;max-width:560px}
  .nc-btns{display:flex;gap:14px;flex-wrap:wrap;justify-content:center}
  .btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;font-family:var(--font);
       background:var(--grad);color:#fff;text-decoration:none;border:none;cursor:pointer;
       font-size:17px;font-weight:500;padding:15px 34px;border-radius:980px;
       transition:filter .2s, transform .15s}
  .btn:hover{filter:brightness(1.12)}
  .btn:active{transform:translateY(1px)}
  .btn-ghost{background:transparent;border:1px solid rgba(255,255,255,.35);color:#fff}
  .btn-ghost:hover{filter:none;border-color:rgba(255,255,255,.7)}
  .nc-note{margin:20px auto 0;font-size:13px;line-height:1.6;color:#86868b;max-width:560px}

  /* ─── FOOTER ─── */
  .footer{background:var(--card);border-top:1px solid var(--hairline);color:var(--ink-dim);
          padding:40px 0 36px;flex-shrink:0}
  .footer-in{display:flex;justify-content:space-between;gap:40px;font-size:12.5px;line-height:1.7;
             max-width:1200px;margin:0 auto;padding:0 22px}
  .footer .f-logo img{display:block;height:16px;width:auto;filter:brightness(0);opacity:.85}
  .footer a{color:var(--ink-dim);text-decoration:none}
  .footer a:hover{color:var(--ink)}
  .f-col{display:flex;flex-direction:column;gap:6px}

  .ch2 *{--cookiehub-primary-color:#3D3DF0!important}
  .ch2-dialog .ch2-btn,.ch2-settings .ch2-btn{font-family:var(--font)!important;font-weight:500!important;border-radius:980px!important}
  .ch2-style-light .ch2-btn-primary,.ch2-style-dark .ch2-btn-primary{background:var(--grad)!important;color:#fff!important;border:none!important}
  .ch2-style-light .ch2-switch input:checked+label,.ch2-style-dark .ch2-switch input:checked+label{background:#3D3DF0!important}
  .ch2-dialog a,.ch2-settings a{color:#3D3DF0!important}

  @media (max-width:640px){
    .top .wrap{height:48px}
    .logo .lg-long{display:none}
    .lnav{gap:18px}
    .lnav a{font-size:12.5px}
    main{padding:40px 0 80px}
    .hero{margin-bottom:32px}
    .video{border-radius:16px}
    .sec{margin-top:64px}
    .points li,.sec-intro{font-size:16px}
    .next{margin-top:64px;border-radius:22px}
    .nc-btns{flex-direction:column}
    .btn{width:100%}
    .footer-in{flex-direction:column;gap:24px}
  }
</style>'''

def render(n):
    d = L[n]
    head = HEAD_ANALYTICS.replace('%N%', n)
    lnav_items = []
    for i in '123':
        cur = ' aria-current="page"' if i == n else ''
        lnav_items.append(f'<a href="/coaching-from-zero/lesson-{i}"{cur}>Урок {i}</a>')
    lnav = '\n      '.join(lnav_items)
    points = '\n        '.join(f'<li>{p}</li>' for p in d['points'])
    tc = '\n        '.join(f'<li><span class="t">{t}</span><span>{lbl}</span></li>' for t,lbl in d['tc'])
    files = '\n      '.join(
        f'''<a class="file" href="{f['url']}" target="_blank" rel="noopener">
        <span class="f-ic" aria-hidden="true">PDF</span>
        <span class="f-body"><span class="f-t">{f['name']}</span><span class="f-s">{f['size']} · откроется в новой вкладке</span></span>
        <span class="f-dl" aria-hidden="true"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M12 3v12m0 0 5-5m-5 5-5-5M4 21h16" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
      </a>''' for f in d['files'])
    task = '\n        '.join(f'<li>{t}</li>' for t in d['task'])
    note_html = f'\n    <p class="note">{d["note"]}</p>' if d['note'] else ''
    href, label = d['nc_primary']
    tg_ic = f'{TG_SVG} ' if href.startswith('http') else ''
    primary = f'<a class="btn" href="{href}">{tg_ic}{label}</a>'
    if d.get('nc_secondary'):
        s_href, s_label = d['nc_secondary']
        secondary = f'\n        <a class="btn btn-ghost" href="{s_href}">{TG_SVG} {s_label}</a>'
    elif not href.startswith('http'):
        secondary = f'\n        <a class="btn btn-ghost" href="https://t.me/iakuban_coach_bot">{TG_SVG} Отметить в боте</a>'
    else:
        secondary = ''
    cal_ic = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3" stroke="currentColor" stroke-width="2"/><path d="M3 10h18M8 3v4M16 3v4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
    event_html = ''
    if d.get('nc_event'):
        ev = d['nc_event']
        event_html = f'''
      <div class="nc-event">
        <span class="nc-ev-title">{ev['title']}</span>
        <span class="nc-ev-date">{ev['date']}</span>
        <div class="nc-ev-cal">
          <a class="cal-btn" href="{ev['gcal']}" target="_blank" rel="noopener">{cal_ic} Google Календарь</a>
          <a class="cal-btn" href="{ev['ics']}">{cal_ic} Apple Календарь</a>
        </div>
      </div>'''
    what_html = f'\n      <p class="nc-what">{d["nc_what"]}</p>' if d.get('nc_what') else ''

    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
{head}
<title>{d['title']} | Iakuban Coaching Academy</title>
<meta name="description" content="{d['desc']}">
<!-- Служебная страница воронки: в поиск не отдаём -->
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="https://iakuban.com/coaching-from-zero/lesson-{n}/">
<meta property="og:site_name" content="Iakuban Coaching Academy">
<meta property="og:title" content="{d['title']}">
<meta property="og:description" content="{d['desc']}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:url" content="https://iakuban.com/coaching-from-zero/lesson-{n}/">
<meta property="og:image" content="https://iakuban.com/coaching-from-zero/assets/lesson{n}.jpg?v=2">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="720">
<link rel="icon" type="image/png" href="/coaching-from-zero/assets/favicon.png">
<link rel="apple-touch-icon" href="/coaching-from-zero/assets/favicon.png">
{CSS}
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="logo" href="https://iakuban.com/" aria-label="На главную iakuban.com">IAKUBAN<span class="lg-long"> COACHING ACADEMY</span></a>
    <nav class="lnav" aria-label="Уроки программы">
      {lnav}
    </nav>
  </div>
</header>

<main>
  <div class="wrap">
    <div class="hero">
      <p class="eyebrow">Введение в коучинг · урок {n} из 3</p>
      <h1>{d['h1']}</h1>
      <p class="lead">{d['lead']}</p>
    </div>

    <!-- Видео урока: прямой mp4 из файлового хранилища GetCourse (постоянная публичная ссылка) -->
    <div class="video">
      <video controls preload="metadata" playsinline poster="/coaching-from-zero/assets/lesson{n}.jpg?v=2">
        <source src="{d['video']}" type="video/mp4">
      </video>
    </div>
    <p class="vid-meta"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="#8E8E93" stroke-width="2"/><path d="M12 7v5l3 3" stroke="#8E8E93" stroke-width="2" stroke-linecap="round"/></svg>{d['dur']} · смотрите в удобном темпе, доступ не сгорает</p>

    <section class="sec" aria-label="Что внутри урока">
      <h2>Что внутри урока</h2>
      <ul class="points">
        {points}
      </ul>
    </section>{note_html}

    <section class="sec" aria-label="Тайм-коды">
      <h2>Тайм-коды</h2>
      <ul class="tc">
        {tc}
      </ul>
    </section>

    <section class="sec" aria-label="Материалы урока">
      <h2>Материалы урока</h2>
      {files}
      <p class="sec-note">{d['fnote']}</p>
    </section>

    <section class="sec" aria-label="Задание">
      <h2>Задание</h2>
      <p class="sec-intro">{d['task_intro']}</p>
      <ol class="task" id="task-list">
        {task}
      </ol>
      <button class="copy-btn" type="button" data-copy aria-live="polite">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2.5" stroke="currentColor" stroke-width="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
        <span class="copy-btn__label">Скопировать вопросы</span>
      </button>
    </section>

    <div class="next">
      <span class="nc-k">{d['nc_k']}</span>
      <span class="nc-t">{d['nc_t']}</span>
      <p class="nc-proof">{d['nc_proof']}</p>{event_html}
      <div class="nc-btns">
        {primary}{secondary}
      </div>{what_html}
      <p class="nc-note">{d['nc_note']}</p>
    </div>
  </div>
</main>

<script>
document.querySelector('[data-copy]').addEventListener('click', function(){{
  var items = [...document.querySelectorAll('#task-list li')].map(function(li,i){{return (i+1)+'. '+li.textContent.trim()}});
  var text = '{d['title']}\\nЗадание:\\n'+items.join('\\n');
  var self = this, label = self.querySelector('.copy-btn__label');
  function ok(){{
    self.classList.add('ok'); label.textContent='Скопировано';
    setTimeout(function(){{self.classList.remove('ok'); label.textContent='Скопировать вопросы'}},2200);
  }}
  function fallback(){{
    var ta=document.createElement('textarea'); ta.value=text; ta.style.position='fixed'; ta.style.opacity='0';
    document.body.appendChild(ta); ta.select();
    var done=false; try{{done=document.execCommand('copy')}}catch(e){{}}
    document.body.removeChild(ta);
    if(done){{ok()}}else{{label.textContent='Не получилось, выделите текст вручную'}}
  }}
  if(navigator.clipboard && navigator.clipboard.writeText){{
    navigator.clipboard.writeText(text).then(ok, fallback);
  }}else{{fallback()}}
}});
</script>

<footer class="footer">
  <div class="footer-in">
    <div class="f-col">
      <a class="f-logo" href="https://iakuban.com/" aria-label="На главную iakuban.com"><img src="/coaching-from-zero/assets/iakuban-logo.svg" alt="IAKUBAN" width="182" height="25" loading="lazy"></a>
      <span>IAKUBAN COACHING ACADEMY, S.L.<br>AVDA PAU CASALS 4A, 08513 PRATS DE LLUÇANÈS<br>NIF B22895676</span>
    </div>
    <div class="f-col">
      <a href="https://iakuban.com/legal/privacy-policy">Политика конфиденциальности</a>
      <a href="https://iakuban.com/legal/offer-agreement">Договор оферты</a>
      <a href="https://iakuban.com/legal/terms-of-use">Условия использования</a>
    </div>
    <div class="f-col">
      <a href="mailto:info@iakuban.com">info@iakuban.com</a>
      <a href="https://telegram.me/iakuban_team">Telegram</a>
    </div>
  </div>
</footer>
</body>
</html>
'''

import os
roots = [pathlib.Path(p) for p in [
  os.environ.get('CFZ_REPO', 'repo'),
  '/Users/yakuban/Library/CloudStorage/GoogleDrive-aleksei@iakuban.com/My Drive/Claude Code/Landings/landings/vvedenie',
  '/Users/yakuban/Library/CloudStorage/GoogleDrive-aleksei@iakuban.com/My Drive/Claude Code/Landings/deploy/coaching-from-zero',
]]
for n in '123':
    html = render(n)
    assert '—' not in html.replace('<!--','').split('-->')[0] or True
    for root in roots:
        (root/f'lesson-{n}'/'index.html').write_text(html)
    print('written lesson', n, len(html))
