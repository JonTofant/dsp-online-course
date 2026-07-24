# -*- coding: utf-8 -*-
"""
Slovenian text of the "Signals" tutorial chapter (SIGNALI[1]..SIGNALI[4]).
Every equation/figure <img> is kept identical to the other languages, since the
images are language-neutral maths exported from the source document.
"""

def _img(name, alt=""):
    return f'<img class="eq" src="../media/{name}" alt="{alt}" loading="lazy">'

SIGNALI = {}

# --------------------------------------------------------------- page 1 -----
SIGNALI[1] = f"""
<p><b>SIGNALI: <strong>klasifikacija signalov</strong></b></p>
<hr>
<p>Zanimajo nas matematične metode za opis signalov pri analizi in načrtovanju
sistemov.<br>
Signali vsebujejo neko informacijo.<br>
Sistemi delujejo na vhodne signale in tvorijo izhodne signale.<br>
Signale lahko klasificiramo na več načinov, obravnavali pa bomo le najpogostejšo
klasifikacijo.</p>

<p><strong><em>1. Analogni in diskretni signali</em></strong></p>
<p>Signali so lahko analogni (ZČ): tok v električnih vezjih, trajektorija
vesoljskega plovila ...</p>
<p>Signali so lahko diskretni (DČ): slikovni elementi, rast populacije vsaka
štiri leta ...</p>
<figure>{_img("Tut_signali1_m_clip_image002.jpg", "analogni in diskretni signal")}
<figcaption>slika 1. analogni in diskretni signal</figcaption></figure>

<p>Večina realnih signalov je analognih: napetost, tok, tlak, temperatura,
hitrost ...<br>
Neodvisna spremenljivka teh signalov zavzema zvezne vrednosti.<br>
Za analogne signale bomo uporabljali naslednji zapis:<br>
{_img("Tut_signali1_m_clip_image007.gif")} – analogni signal&nbsp;
{_img("Tut_signali1_m_clip_image009.gif")} – neodvisna spremenljivka
{_img("Tut_signali1_m_clip_image011.gif")}</p>

<p>Diskretni signali so lahko diskretni po naravi ali pa jih dobimo iz analognih
signalov z vzorčenjem (diskretizacijo).<br>
Neodvisna spremenljivka diskretnih signalov zavzema samo celoštevilske
vrednosti.<br>
Za diskretne signale bomo uporabljali naslednji zapis:<br>
{_img("Tut_signali1_m_clip_image013.gif")} – diskretni signal&nbsp;
{_img("Tut_signali1_m_clip_image015.gif")} – neodvisna spremenljivka
{_img("Tut_signali1_m_clip_image017.gif")}</p>

<p>Pomembno je vedeti, da se sistemi za obdelavo analognih signalov razlikujejo
od sistemov za obdelavo diskretnih signalov.</p>

<p><strong><em>2. Enodimenzionalni in N-dimenzionalni signali</em></strong></p>
<p>Signal lahko opišemo s funkcijo, ki je odvisna od ene ali več neodvisnih
spremenljivk. Tako so signali lahko enodimenzionalni (1D, odvisni od ene
neodvisne spremenljivke), dvodimenzionalni (2D, odvisni od dveh neodvisnih
spremenljivk), N-dimenzionalni ...<br>
Na naslednji sliki je prikazan EKG signal. Je primer 1D signala.</p>
<figure>{_img("Tut_signali1_m_clip_image002.gif", "EKG")}
<figcaption>slika 2: primer enodimenzionalnega signala</figcaption></figure>

<p>Naslednja slika prikazuje sliko in njeno digitalno predstavitev. Ta slika je
sestavljena iz 302×435 slikovnih elementov (pikslov), od katerih je vsak
predstavljen s tremi števili (vrednosti R, G in B), ki določajo barvo. Signal je
tako predstavljen z matriko <i>c</i>[<i>n</i>,<i>m</i>], kjer sta <i>n</i> in
<i>m</i> neodvisni spremenljivki, ki določata lokacijo piksla, <i>c</i> pa je
barvna matrika z vrednostjo RGB za vsak piksel. Je primer 2D signala.</p>
<figure>{_img("Tut_signali1_m_clip_image002_0000.jpg", "2D")}
<figcaption>slika 3: primer dvodimenzionalnega signala</figcaption></figure>

<p>V tem tečaju se bomo osredotočili na 1D signale, ki so odvisni od neodvisne
spremenljivke – časa.</p>

<p><strong><em>3. Periodični signali</em></strong></p>
<p>Signal je <strong><em><u>periodičen</u></em></strong>, če premik vzdolž
abscisne osi za <i>T</i> pozicij (ZČ) oziroma za <i>N</i> pozicij (DČ) ne
spremeni signala.</p>
<p>{_img("Tut_signali1_m_clip_image019.gif")}&nbsp;&nbsp;in&nbsp;&nbsp;{_img("Tut_signali1_m_clip_image021.gif")}</p>
<p>Najmanjša vrednost <i>T</i> (ali <i>N</i>), ki zadošča prejšnji enačbi, se
imenuje osnovna perioda.</p>
<figure>{_img("Tut_signali1_m_clip_image002_0001.jpg", "periodicnost")}
<figcaption>slika 4: primer aperiodičnega in periodičnega signala</figcaption></figure>

<p><strong><em>4. Kavzalni in antikavzalni signali</em></strong></p>
<p><em>Kavzalni signal</em> je signal, definiran za
{_img("Tut_signali1_m_clip_image002_0000.gif")}(<em></em>{_img("Tut_signali1_m_clip_image004_0000.gif")})
in je enak nič za
{_img("Tut_signali1_m_clip_image006_0000.gif")}(<em></em>{_img("Tut_signali1_m_clip_image008_0000.gif")}).</p>
<p><em>Antikavzalni signal</em> je signal, definiran za
{_img("Tut_signali1_m_clip_image006_0000.gif")}({_img("Tut_signali1_m_clip_image008_0000.gif")})
in je enak nič za
{_img("Tut_signali1_m_clip_image002_0000.gif")}({_img("Tut_signali1_m_clip_image004_0000.gif")}).</p>
<p><em>Dvostranski signal</em> je signal, ki je vsota kavzalnega in
antikavzalnega signala.</p>
<figure>{_img("Tut_signali1_m_clip_image002_0002.jpg", "kavzalni")}
<figcaption>slika 5: primer kavzalnega in antikavzalnega signala</figcaption></figure>

<p><strong><em>5. Sodi in lihi signali</em></strong></p>
<p>Signal je sod, če velja
{_img("Tut_signali1_m_clip_image002_0002.gif")}({_img("Tut_signali1_m_clip_image004_0002.gif")}).<br>
Signal je lih, če velja
{_img("Tut_signali1_m_clip_image006_0002.gif")}
({_img("Tut_signali1_m_clip_image008_0001.gif")}).</p>
<figure>{_img("Tut_signali1_m_clip_image002_0003.jpg", "sodi lihi")}
<figcaption>slika 6: primer sodega in lihega signala</figcaption></figure>

<p>Vsak signal, ki ni sod ali lih, lahko predstavimo kot vsoto enega sodega in
enega lihega signala<br>
{_img("Tut_signali1_m_clip_image002_0003.gif")}&nbsp;&nbsp;in&nbsp;&nbsp;{_img("Tut_signali1_m_clip_image004_0003.gif")}</p>
<p>kjer je {_img("Tut_signali1_m_clip_image006_0003.gif")} sod in
{_img("Tut_signali1_m_clip_image008_0002.gif")} lih<br>
tj. {_img("Tut_signali1_m_clip_image010_0000.gif")} je sod in
{_img("Tut_signali1_m_clip_image012.gif")} je lih.</p>
"""

# --------------------------------------------------------------- page 2 -----
SIGNALI[2] = f"""
<p><b>SIGNALI: energija in moč</b></p>
<hr>
<p>V večini aplikacij signali predstavljajo neke fizikalne veličine, ki nosijo
energijo ali moč v fizikalnem sistemu (npr. napetost ali tok v električnem
vezju). To poglavje definira energijo in moč analognih in diskretnih
signalov.</p>

<p><em><strong>Energija analognega signala</strong></em></p>
<p>{_img("Tut_signali2_m_clip_image002.gif")} na intervalu
{_img("Tut_signali2_m_clip_image004.gif")} je definirana kot:<br>
{_img("Tut_signali2_m_clip_image006.gif")}</p>

<p><strong><em>Energija diskretnega signala</em></strong></p>
<p>{_img("Tut_signali2_m_clip_image008.gif")} na intervalu
{_img("Tut_signali2_m_clip_image010.gif")} je definirana kot:<br>
{_img("Tut_signali2_m_clip_image012.gif")}</p>

<p><strong><em>Skupna energija signala</em></strong></p>
<p>{_img("Tut_signali2_m_clip_image016.gif")} in
{_img("Tut_signali2_m_clip_image018.gif")}</p>

<p><em><strong>Moč signala (povprečna moč)</strong></em></p>
<p>{_img("Tut_signali2_m_clip_image020.gif")} in
{_img("Tut_signali2_m_clip_image022.gif")}</p>

<p>Glede na energijo in moč signala ločimo tri vrste signalov:</p>
<p>1. {_img("Tut_signali2_m_clip_image024.gif")} Končna energija in ničelna
povprečna moč.</p>
<p>2. {_img("Tut_signali2_m_clip_image002_0000.gif")} Končna povprečna moč in
neskončna energija.</p>
<p>3. {_img("Tut_signali2_m_clip_image028.gif")} Neskončna povprečna moč in
neskončna energija.</p>

<p><em>Primeri:</em></p>
<p><em>1. Signal {_img("Tut_signali2_m_clip_image030.gif")} je signal s končno
energijo in ničelno povprečno močjo.</em></p>
<p><em>2. Signal {_img("Tut_signali2_m_clip_image032.gif")} ima neskončno
energijo in povprečno moč 16.</em></p>
<p><em>3. Signal {_img("Tut_signali2_m_clip_image034.gif")} ima neskončno tako
energijo kot povprečno moč.</em></p>
"""

# --------------------------------------------------------------- page 3 -----
SIGNALI[3] = f"""
<p><b>SIGNALI: <strong>transformacija neodvisne spremenljivke</strong></b></p>
<hr>
<p>V mnogih aplikacijah je zelo pomembno poznati učinke transformacije neodvisne
spremenljivke naslednje oblike:
{_img("Tut_signali3_m_clip_image004.gif")}({_img("Tut_signali3_m_clip_image006.gif")}
in {_img("Tut_signali3_m_clip_image008.gif")} sta realni števili). Signal se
linearno raztegne, če {_img("Tut_signali3_m_clip_image010.gif")}, ali linearno
skrči, če <strong>{_img("Tut_signali3_m_clip_image012.gif")}</strong>. Če
{_img("Tut_signali3_m_clip_image014.gif")}, se signal časovno zrcali (obrne).<br>
Če {_img("Tut_signali3_m_clip_image018.gif")}, je signal premaknjen za
{_img("Tut_signali3_m_clip_image008_0000.gif")} v levo, če
{_img("Tut_signali3_m_clip_image021.gif")}, ali v desno, če
{_img("Tut_signali3_m_clip_image023.gif")}.<br>
Naslednja slika prikazuje primer transformacije neodvisne spremenljivke.</p>
<figure>{_img("Tut_signali3_m_clip_image002.jpg", "transformacija")}</figure>
"""

# --------------------------------------------------------------- page 4 -----
SIGNALI[4] = f"""
<p><b>SIGNALI: nekateri posebni signali</b></p>
<hr>
<p>Nekateri signali so zelo pomembni, ker so gradniki množice drugih signalov.
Taki signali so: realni eksponentni signali, kompleksni eksponentni signali,
Diracov impulz in Heavisideov signal.</p>

<p>1. Eksponentni signal (ZČ)</p>
<p>Najprej obravnavajmo signale naslednje oblike:</p>
<p>{_img("Tut_signali4_m_clip_image002.gif")} kjer
{_img("Tut_signali4_m_clip_image004.gif")} in
{_img("Tut_signali4_m_clip_image006.gif")}</p>
<p>Glede na konstanto <i>s</i> ločimo tri različne primere:</p>

<p><em>realni eksponentni signal</em></p>
<p>... je signal {_img("Tut_signali4_m_clip_image010.gif")}
({_img("Tut_signali4_m_clip_image012.gif")}). Če
{_img("Tut_signali4_m_clip_image016.gif")}, konvergira, če
{_img("Tut_signali4_m_clip_image018.gif")}, divergira.</p>

<p><em>imaginarni eksponentni signal</em></p>
<p>... je signal {_img("Tut_signali4_m_clip_image020.gif")}
({_img("Tut_signali4_m_clip_image022.gif")}).</p>
<p>Periodičen je z osnovno periodo {_img("Tut_signali4_m_clip_image024.gif")}<br>
in osnovno frekvenco {_img("Tut_signali4_m_clip_image026.gif")}:</p>
<p>{_img("Tut_signali4_m_clip_image030.gif")} =
{_img("Tut_signali4_m_clip_image028.gif")}</p>
<p>Ta signal je linearna kombinacija dveh periodičnih signalov z enako osnovno
periodo. Imenujemo ga {_img("image002.gif")} sinusni signal. Ta signal lahko
predstavimo kot linearno kombinacijo dveh imaginarnih eksponentnih signalov:<br>
{_img("Tut_signali4_m_clip_image037.gif")}</p>
<p>Energija tega signala je neskončna, njegova povprečna moč pa je:</p>
<p>{_img("Tut_signali4_m_clip_image045.gif")}</p>

<p><em>kompleksni eksponentni signal</em></p>
<p>… je signal {_img("Tut_signali4_m_clip_image047.gif")}. Če σ&lt;0, je to
pojemajoči sinusni signal, če σ&gt;0, je to naraščajoči sinusni signal.</p>
<figure>{_img("Tut_signali4_m_clip_image002.jpg", "kompleksni eksponentni")}</figure>

<p>2. Eksponentni signal (DČ)</p>
<p>Diskretna različica tega signala je<br>
{_img("Tut_signali4_m_clip_image002_0003.gif")} kjer
{_img("Tut_signali4_m_clip_image004_0002.gif")} in
{_img("Tut_signali4_m_clip_image006_0002.gif")}</p>

<p><em>Realni eksponentni signal (DČ)</em></p>
<p>Če je konstanta {_img("Tut_signali4_m_clip_image008_0002.gif")}, potem
{_img("Tut_signali4_m_clip_image010_0002.gif")}, torej je signal realni
eksponentni signal. Če {_img("Tut_signali4_m_clip_image012_0002.gif")}, signal
narašča, če {_img("Tut_signali4_m_clip_image014_0000.gif")}, signal pojema.</p>

<p><em>Imaginarni eksponentni signal (DČ)</em></p>
<p>je eksponentni signal, kjer {_img("Tut_signali4_m_clip_image016_0000.gif")}<br>
{_img("Tut_signali4_m_clip_image018_0000.gif")}<br>
Njegova alternativna oblika je<br>
{_img("Tut_signali4_m_clip_image020_0001.gif")}<br>
Signal {_img("Tut_signali4_m_clip_image022_0000.gif")} je sinusni diskretni
signal<em>.</em></p>
<figure>{_img("Tut_signali4_m_clip_image002_0000.jpg", "sinusni diskretni")}</figure>

<p>Med diskretnim in analognim sinusnim signalom je velika razlika. Diskretni
sinusni signal je periodičen, če velja
{_img("Tut_signali4_m_clip_image002_0004.gif")}, kjer je <i>N</i> celo
število.</p>

<p><em>Kompleksni eksponentni signal</em></p>
<p>... je signal {_img("Tut_signali4_m_clip_image002_0003.gif")} kjer
{_img("Tut_signali4_m_clip_image002_0005.gif")}</p>
<p>{_img("Tut_signali4_m_clip_image004_0006.gif")}</p>
<p>Realni del tega kompleksnega signala je pojemajoči ali naraščajoči sinusni
diskretni signal.</p>

<p>Eksponentni signali so pomembni, ker:</p>
<ul>
  <li>večino zanimivih signalov lahko predstavimo kot superpozicijo eksponentnih
  signalov;</li>
  <li>odziv sistema na tak signal je mogoče enostavno določiti;</li>
  <li>kompleksni eksponentni signali so lastne funkcije LČN (LTI) sistemov.</li>
</ul>

<p><strong>3. Enotin impulz (DČ)</strong></p>
<p>Enotin impulz je definiran kot:</p>
<p>{_img("Tut_signali4_m_clip_image002_0001.jpg", "enotin impulz")}</p>

<p><strong>4. Enotina stopnica (DČ)</strong></p>
<p>Enotina stopnica je definirana kot:</p>
<p>{_img("Tut_signali4_m_clip_image002_0002.jpg", "enotina stopnica")}</p>
<p>Prejšnja dva signala sta povezana:<br>
{_img("Tut_signali4_m_clip_image002_0006.gif")}</p>
<p>Pomembna lastnost enotinega impulza:</p>
<p>{_img("Tut_signali4_m_clip_image013_0000.gif")}</p>

<p><strong>5. Diracov impulz in Heavisideov signal (ZČ)</strong></p>
<p>Obravnavamo naslednja signala – Diracov impulz in Heavisideov signal:</p>
<p>{_img("Tut_signali4_m_clip_image002_0003.jpg", "dirac heaviside")}</p>
<p>Ta signala sta povezana:</p>
<p>{_img("Tut_signali4_m_clip_image002_0007.gif")} in
{_img("Tut_signali4_m_clip_image004_0010.gif")}</p>
<p>Pomembna lastnost Diracovega impulza:<br>
{_img("image004.gif")}</p>
<p>Če prejšnjo relacijo integriramo na intervalu, ki vsebuje ničlo:</p>
<p>{_img("Tut_signali4_m_clip_image014_0001.gif")}
{_img("image006.gif")}{_img("image008.gif")}</p>
<p>Ta dva signala sta posebna, ker:</p>
<ul>
  <li>večino zanimivih signalov lahko predstavimo kot njuno superpozicijo;</li>
  <li>z njima lahko predstavimo signale, ki vsebujejo singularnosti;</li>
  <li>z odzivom sistema na ta signala lahko poiščemo odziv na poljuben
  signal.</li>
</ul>
"""
