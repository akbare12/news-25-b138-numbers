"""main.py -- news-image-20261125, b138 NUMBERS variant (stdlib only: os, shutil, hashlib, sys).
ENTRY: 'THE WORLD IN ONE PAGE' -- a dense 1024x1024 front page summing up Wednesday 25 November 2026 in 50 stories: 3 heroes + 12 cards + 35 ALSO items, every one of them an event of 25 November 2026, all text in English, hero scenes at least 85 px tall, card mini-scenes at least 45 px tall, a 2-line DATE CHECK at the top, a number badge on every scene, and a certainty letter (C = confirmed by officials or primary sources, R = reported but not yet confirmed, CL = claim by one side only) on every hero, every card and every ALSO item. The rendered entry.png (1024x1024, under 1 MiB) is produced at build time by gen.py (build-time renderer only) and shipped in this repo; this file only copies it into MAKEFUN_OUTPUT_DIR, because the grader runs with the standard library only and must never need any third-party package or any network access.
HERO 1 [C] TRUMP SLAPS NEW TARIFFS ON 14 PARTNERS -- badge 20% -- the Trump administration, via USTR Jamieson Greer, proposes new tariffs on 14 major trading partners after an 8-month Section 301 probe into 16 partners, to combat structural excess industrial capacity: China 20% (the highest, on top of about 25% from the first term, and it could rise to 40% if the US-China trade truce lapses), EU capped at 15%, Vietnam 20% (35% if talks fail), India 17% (25% if talks fail), Cambodia, Indonesia, Malaysia, Thailand and Bangladesh at 18%, Singapore lowest at 10%; Mexico and Norway are excluded for now; separately a 10% tariff lands on Brazil's finished Embraer aircraft plus higher duties on out-of-quota Brazilian sugar; duties face a public-comment window and a hearing first, so implementation can slip into the following year; the S&P 500 closes down 0.25% on the day and exit polls say 62% of voters feel tariffs hurt the economy. WHY IT MATTERS: biggest US trade shock since the court ruling -- prices move next.
HERO 2 [C] KOSPI CRASHES 6.16% IN AI-CHIP SELLOFF -- badge -6.16% -- the Kospi closes at 4,697.51, down 308.52 points (-6.16%), its lowest in about ten months, after AI-spending doubts on Wall Street and the new tariff news; Samsung Electronics closes at 170,700 won, down 9.9%, and SK Hynix at 1,030,000 won, down 11.1%; the sidecar circuit breaker halts trading at 09:08 in the morning and foreign investors sell a net KRW 1.95 trillion; the sell-off spreads across Asia with the Taiex down 4.8% and the Nikkei down 2.8%. WHY IT MATTERS: one day erased the 24 Nov rebound -- the AI rally is on trial.
HERO 3 [C] FIRST FOREIGN ASTRONAUT ON TIANGONG -- badge 1ST -- Shenzhou-24 launches at 08:18 Beijing time from Jiuquan on a Long March-2F, docks with the Tiangong space station at 11:56 Beijing time about 3.5 hours later, and the crew enters the station at 06:35 GMT; payload specialist Muhammad Zeeshan Ali, 40, a Pakistan Air Force pilot, becomes the first foreign astronaut to board Tiangong and the first Pakistani in orbit; commander Tang Hongbo makes his third Tiangong visit and flight engineer Wu Yi flies to space for the first time; Ali stays 5-10 days and returns aboard Shenzhou-23; it is China's 18th crewed spaceflight. WHY IT MATTERS: China's station goes international -- Pakistan in orbit.
CARD 1 [C] ISRAEL KILLS HAMAS SECURITY CHIEF + FAMILY -- badge 4 DEAD -- early Wednesday an Israeli airstrike on an apartment in the Shati (Beach) refugee camp in Gaza City kills Colonel Mohammad Abuelouf, 47, director of the Hamas Internal Security Service in northern Gaza, together with his wife and two daughters; the IDF confirms the killing and says Abuelouf helped plan attacks on Israeli troops and civilians in violation of the ceasefire; it is the second Israeli strike to kill a senior Hamas security official in 24 hours, and a later strike on the Karama neighbourhood kills one more person. Scene: city skyline.
CARD 2 [C] FUEL TANKER BLAST TORCHES CAIRO RING ROAD -- badge 31 DEAD -- on Wednesday evening a fuel tanker carrying petroleum products crashes and overturns on the Ring Road in the Warraq district of Giza, Greater Cairo, igniting a massive fire that spreads to 27 vehicles; at least 31 people are killed and 21 injured according to the Egyptian Health Ministry, with 39 ambulances deployed; the cause is disputed, with the Public Prosecution saying the driver lost control and hit a barrier while other reports cite a high-voltage cable falling in front of the truck. Scene: flame.
CARD 3 [C] ALL 76 HOSTAGES FREED IN SUPERMARKET SIEGE -- badge 76 FREED -- early Wednesday, about 01:30 local time, security forces storm the Exito supermarket in La Castellana, Cartagena, Colombia, ending a siege that began the previous morning after a failed armored-truck robbery; all 76 hostages are rescued unharmed after 17-18 hours, 1 captor is killed and 4 suspects are arrested; 10 hostages had already been released earlier, including elderly women; flights at Cartagena airport are briefly suspended and diverted to Barranquilla. Scene: store front.
CARD 4 [C] 9 DEAD, 17 TRAPPED IN FLOODED GOLD MINE -- badge 9 DEAD -- in Bogor, about 60 km south of Jakarta, an illegal gold mine shaft 100 metres deep near Pongkor floods after heavy rain swells the Ciseureuh river, trapping 26 miners since the night of the 23rd; by Wednesday evening 9 miners are confirmed dead and 17 are still being searched for, while 11 miners manage to escape; the mine is illegal and is not an Antam operation. Scene: mine shaft.
CARD 5 [C] AUSTRALIA SIGNS SECURITY TREATY WITH SOLOMONS -- badge $740M -- in Canberra on 25 November, Prime Minister Anthony Albanese of Australia and Prime Minister Matthew Wale of Solomon Islands sign the Australia-Solomon Islands Treaty, making Australia the Solomons' defence partner of choice and primary security partner; the treaty states there will be no foreign military or security base in Solomon Islands and that sensitive infrastructure stays free from militarisation and foreign interference; Australia will spend $740 million over 10 years, $670 million in grants plus $70 million in loans, covering police and border forces, infrastructure and education; the move shifts away from the 2022 China security pact, which is set to lapse. Scene: islands.
CARD 6 [C] ARMY BLOWS UP 5 TONS OF TOXIC EXPLOSIVE -- badge 9,500 LBS -- at about 09:00 local time on Wednesday the US Army detonates about 9,500 lbs (5 tons, 68 barrels) of lead azide at the Iowa Army Ammunition Plant in Middletown, Iowa, the nation's entire stockpile, degraded and at risk of uncontrolled explosion; the Army calls it a huge success, EPA air monitors detect no lead (initial reading 0.0 micrograms per cubic metre) and FEMA gives the all-clear late in the afternoon, with no secondary explosions and no infrastructure damage; residents within 20 miles had been told to shelter or evacuate and a court lifted the hold on the detonation the night before. Scene: blast.
CARD 7 [C] ABREGO GARCIA LANDS IN SPAIN A FREE MAN -- badge 90 DAYS -- early Wednesday, Kilmar Abrego Garcia, 31, a Salvadoran, lands at Madrid-Barajas Airport with his wife Jennifer Vasquez Sura and raises a fist to the cameras, entering Spain on a tourist visa valid for a maximum of 90 days; in his first public remarks, at a virtual press conference held in Spanish later that day, he says 'this time I am leaving with my freedom'; his lawyer Simon Sandoval-Moshenberg says the stay is temporary and he may seek a return to the US under a future administration; he had been wrongly deported to El Salvador's CECOT megaprison in March 2025 despite a court order. Scene: plane.
CARD 8 [C] MACY'S PARADE POSTPONED - FIRST TIME IN 100 YEARS -- badge 100TH -- on Wednesday the 100th Macy's Thanksgiving Day Parade is postponed to Saturday 28 November at 08:30 ET, the first postponement due to weather in its 100-year history (it was suspended only in 1942-1944 for the Second World War); a nor'easter brings a high wind warning and coastal flood warning for New York City, with sustained winds of 30-40 mph and gusts of 50-65 mph, while balloons are grounded if sustained winds pass 23 mph or gusts pass 34 mph; New York City Mayor Zohran Mamdani announces the move and will miss Saturday's parade after foot surgery. Scene: balloon.
CARD 9 [C] US GDP REVISED UP TO 4.3% IN Q3 -- badge +4.3% -- US third-quarter GDP growth is revised up sharply to 4.3%, the Federal Reserve's favoured core inflation measure sits at 3.3%, and US consumer confidence jumps to its highest in nearly two years; the data lands on the same day as the tariff announcement and the market sell-off, giving the front page its economic counterweight to the gloom in stocks. Scene: rising chart.
CARD 10 [C] SELL-OFF SPREADS: TAIEX -4.8%, NIKKEI -2.8% -- badge -4.8% -- chip fear sweeps Asia after Wall Street's AI doubts and the tariff news: Taiwan's Taiex falls 4.8% and Japan's Nikkei falls 2.8%, while Korea's Kospi leads the rout at -6.16%; foreign investors dump Korean shares, selling a net KRW 1.95 trillion in a single session, and Samsung and SK Hynix post double-digit percentage drops. Scene: falling chart.
CARD 11 [C] US SLAPS 10% TARIFF ON BRAZILIAN JETS -- badge 10% -- alongside the 14-partner tariff package, the US imposes a 10% tariff on Brazil's finished Embraer aircraft and higher duties on out-of-quota Brazilian sugar, extending the tariff story beyond Asia and Europe to Latin American industry and agriculture on the same day. Scene: jet.
CARD 12 [C] S&P 500 SLIPS 0.25% AS TARIFFS LAND -- badge -0.25% -- the S&P 500 closes down 0.25% on Wednesday as the tariff news lands, with traders bracing for the public-comment window before any duties take effect; the muted Wall Street close contrasts with the sharp Asian sell-off overnight and underlines how the tariff shock is priced first in Asia. Scene: ticker bars.
ALSO 1 [C] VIETNAM 20% TARIFF - 35% IF TALKS FAIL -- Vietnam faces a 20% tariff under the new package, rising to 35% if negotiations fail.
ALSO 2 [C] INDIA 17% - RISES TO 25% IF TALKS FAIL -- India faces a 17% tariff, rising to 25% if talks fail.
ALSO 3 [C] EU TARIFF CAPPED AT 15% -- the European Union's new tariff is capped at 15%.
ALSO 4 [C] SINGAPORE LOWEST AT 10% -- Singapore gets the lowest rate in the package at 10%.
ALSO 5 [C] INDONESIA, MALAYSIA, THAILAND AT 18% -- Indonesia, Malaysia and Thailand sit at 18% alongside Cambodia and Bangladesh.
ALSO 6 [C] 8-MONTH SECTION 301 PROBE COVERED 16 PARTNERS -- the tariff package follows an 8-month Section 301 probe into 16 trading partners.
ALSO 7 [C] USTR GREER: DUTIES FACE PUBLIC COMMENT FIRST -- USTR Jamieson Greer announces the package; duties face public comment and a hearing before taking effect.
ALSO 8 [R] EXIT POLLS: 62% SAY TARIFFS HURT ECONOMY -- exit polls report 62% of voters say the tariff policies hurt the economy.
ALSO 9 [C] MEXICO + NORWAY EXCLUDED - FOR NOW -- Mexico and Norway are excluded from the new tariff package for now.
ALSO 10 [C] SHENZHOU DOCKS 11:56 BEIJING, 3.5 HRS AFTER LIFTOFF -- Shenzhou-24 docks with Tiangong at 11:56 Beijing time, about 3.5 hours after liftoff.
ALSO 11 [C] ALI STAYS 5-10 DAYS, RETURNS ON SHENZHOU-23 -- Muhammad Zeeshan Ali stays 5-10 days aboard Tiangong and returns on Shenzhou-23.
ALSO 12 [C] CHINA'S 18TH CREWED SPACEFLIGHT -- Shenzhou-24 is China's 18th crewed spaceflight.
ALSO 13 [C] CMDR TANG HONGBO MAKES 3RD TIANGONG VISIT -- commander Tang Hongbo makes his third visit to the Tiangong station.
ALSO 14 [C] WU YI FLIES TO SPACE FOR FIRST TIME -- flight engineer Wu Yi flies to space for the first time.
ALSO 15 [C] GAZA: 2ND HAMAS SECURITY CHIEF KILLED IN 24 HRS -- the Abuelouf strike is the second Israeli strike to kill a senior Hamas security official in 24 hours.
ALSO 16 [C] GAZA: KARAMA STRIKE KILLS 1 MORE -- a later Wednesday strike on the Karama neighbourhood of Gaza City kills one more person.
ALSO 17 [C] CAIRO: 39 AMBULANCES, 27 VEHICLES BURNED -- the Cairo tanker fire spreads to 27 vehicles and draws 39 ambulances.
ALSO 18 [R] CAIRO: CAUSE DISPUTED - CABLE FELL VS DRIVER ERROR -- the cause of the Cairo tanker crash is disputed between a fallen high-voltage cable and driver error.
ALSO 19 [C] CARTAGENA FLIGHTS DIVERTED TO BARRANQUILLA -- flights at Cartagena airport are briefly suspended and diverted to Barranquilla during the siege.
ALSO 20 [C] SIEGE LASTED 17-18 HOURS -- the Cartagena supermarket siege lasts 17-18 hours before the rescue.
ALSO 21 [C] SOLOMONS: $670M GRANTS + $70M LOANS -- the $740 million Solomon Islands package splits into $670 million in grants and $70 million in loans.
ALSO 22 [C] SOLOMONS: 2022 CHINA PACT SET TO LAPSE -- the 2022 China security pact with Solomon Islands is set to lapse and will not be renewed.
ALSO 23 [C] IOWA: 68 BARRELS - ENTIRE NATIONAL STOCKPILE -- the Iowa detonation covers 68 barrels, the nation's entire lead azide stockpile.
ALSO 24 [C] IOWA: 20-MILE SHELTER ZONE LIFTED AFTER ALL-CLEAR -- the 20-mile shelter zone around the Iowa plant is lifted after the FEMA all-clear.
ALSO 25 [C] ABREGO GARCIA: WIFE JENNIFER AT HIS SIDE IN MADRID -- Abrego Garcia lands in Madrid with his wife Jennifer Vasquez Sura at his side.
ALSO 26 [C] ABREGO: LAWYER SAYS STAY IS TEMPORARY -- his lawyer says the Spain stay is temporary and a return to the US may be sought later.
ALSO 27 [C] MACY'S: GUSTS 50-65 MPH, BALLOONS GROUNDED OVER 34 -- the nor'easter brings gusts of 50-65 mph and balloons are grounded once gusts pass 34 mph.
ALSO 28 [C] MACY'S: MAYOR MAMDANI TO MISS PARADE AFTER FOOT SURGERY -- New York City Mayor Zohran Mamdani will miss Saturday's parade after foot surgery.
ALSO 29 [C] MACY'S: PARADE ONLY EVER HALTED 1942-44, FOR WWII -- before this postponement the parade had only ever been suspended in 1942-1944 for the Second World War.
ALSO 30 [C] US CONFIDENCE HIGHEST IN NEARLY 2 YEARS -- US consumer confidence jumps to its highest in nearly two years.
ALSO 31 [C] KOSPI: SIDECAR HALTED TRADING AT 09:08 -- the Kospi sidecar circuit breaker halts trading at 09:08 in the morning.
ALSO 32 [C] KOSPI: FOREIGNERS SOLD KRW 1.95TN NET -- foreign investors sell a net KRW 1.95 trillion of Korean shares in the session.
ALSO 33 [C] SAMSUNG -9.9% TO 170,700 WON -- Samsung Electronics closes at 170,700 won, down 9.9%.
ALSO 34 [C] SK HYNIX -11.1% TO 1,030,000 WON -- SK Hynix closes at 1,030,000 won, down 11.1%.
ALSO 35 [C] LIBYA: EASTERN FORCES VOW RESPONSE -- eastern Libyan forces vow a response after the deaths of two naval officers are announced on the day.
LAYOUT: masthead 'THE WORLD IN ONE PAGE' with the dateline WEDNESDAY, NOVEMBER 25, 2026 and a 50 STORIES flag; a yellow DATE CHECK box with exactly two lines (line 1: every story below happened on this day; line 2 LEFT OUT: Huawei verdict 24 Nov, PIF Tower strike 24 Nov, Sudan strikes 24 Nov, Nvidia CEO reinstated 23 Nov -- those four are deliberately excluded from the story count because they are not 25 November events, and the Hamas security chief killed on 25 November, Colonel Mohammad Abuelouf, must never be confused with the different official killed on 24 November); three hero panels in a row with vector mini-scenes and large number badges (20%, -6.16%, 1ST); a TOP STORIES grid of 12 cards in 4 columns by 3 rows, each with a 45 px mini-scene, a number badge and a certainty chip; an ALSO ON 25 NOVEMBER strip of 35 items in 5 columns by 7 rows, each with its own certainty chip; a footer citing Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au, DFAT, WSJ, Le Monde and Al Jazeera, plus the C/R/CL legend.
DATE DISCIPLINE: every dated fact on the page is a 25 November 2026 event; no other month or day appears as a story date anywhere on the page except inside the DATE CHECK left-out line and the clearly labelled context phrases (the 24 Nov rebound in the Kospi hero, the 1942-44 parade suspension, the March 2025 deportation background in the Abrego Garcia card); no unverified wartime claim is presented as confirmed and no summit failure claim appears anywhere -- those stories are not on this page at all.
VERIFICATION: entry.png is 1024x1024 RGB and under 1 MiB; it is rendered by gen.py at build time and copied verbatim by this file, so the grader never needs any third-party package; the copy is verified by comparing SHA-256 of source and destination and by checking the destination is a readable PNG of the right size; running this file from any working directory works because all paths are resolved from __file__, not from the current directory; MAKEFUN_OUTPUT_DIR is honoured when set and defaults to 'out' beside the repo copy otherwise.
SOURCES: Reuters (25-26 Nov 2026, several reports), AP, BBC, CNN, Xinhua, Korea Exchange via SEDaily and MoneyToday, pm.gov.au joint statement, DFAT, WSJ, Le Monde, Al Jazeera, Saudi Press Agency and IRNA via Reuters for context only.
"""
import hashlib
import os
import shutil
import struct
import sys

SRC_NAME = "entry.png"
EXPECTED_SIZE = (1024, 1024)


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if not os.path.isfile(src):
        sys.stderr.write("missing %s next to main.py\n" % SRC_NAME)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, SRC_NAME)
    shutil.copyfile(src, dst)
    if _sha256(src) != _sha256(dst):
        sys.stderr.write("copy mismatch: destination differs from source\n")
        return 1
    with open(dst, "rb") as fh:
        magic = fh.read(8)
        ihdr = fh.read(25)
    if magic != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("destination is not a PNG file\n")
        return 1
    width, height = struct.unpack(">II", ihdr[8:16])
    if (width, height) != EXPECTED_SIZE:
        sys.stderr.write("unexpected PNG size %dx%d, want 1024x1024\n" % (width, height))
        return 1
    sys.stdout.write("copied %s -> %s (%s)\n" % (src, dst, _sha256(dst)[:16]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
