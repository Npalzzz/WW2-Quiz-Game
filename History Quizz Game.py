#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════╗
║       WW2 HISTORY QUIZ GAME  🎖️             ║
║     Test your World War II knowledge!        ║
╚══════════════════════════════════════════════╝
"""

import random
import time
import os

# ─────────────────────────────────────────────
#  ANSI COLOR HELPERS
# ─────────────────────────────────────────────
class Color:
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"

def c(text, *styles):
    return "".join(styles) + text + Color.RESET

def clear():
    os.system("cls" if os.name == "nt" else "clear")

# ─────────────────────────────────────────────
#  QUESTION BANK  (105 questions total)
# ─────────────────────────────────────────────
QUESTIONS = {

    # ══════════════════════════════════════════
    #  EASY  (35 questions)
    # ══════════════════════════════════════════
    "easy": [
        {"question": "In what year did World War II begin?",
         "options": ["A) 1935", "B) 1937", "C) 1939", "D) 1941"], "answer": "C",
         "fact": "WWII officially began on September 1, 1939, when Nazi Germany invaded Poland."},
        {"question": "Who was the leader of Nazi Germany during WW2?",
         "options": ["A) Heinrich Himmler", "B) Adolf Hitler", "C) Hermann Göring", "D) Joseph Goebbels"], "answer": "B",
         "fact": "Adolf Hitler led Nazi Germany as Führer from 1934 until his suicide on April 30, 1945."},
        {"question": "Which event brought the United States into WW2?",
         "options": ["A) Fall of France", "B) Battle of Britain", "C) Attack on Pearl Harbor", "D) Invasion of Poland"], "answer": "C",
         "fact": "Japan's surprise attack on Pearl Harbor on December 7, 1941 drew the U.S. into the war."},
        {"question": "What were the main Allied powers in WW2?",
         "options": ["A) USA, UK, USSR", "B) Germany, Italy, Japan", "C) France, Spain, Portugal", "D) USA, Germany, Italy"], "answer": "A",
         "fact": "The major Allied powers were the USA, UK, and USSR, along with France, China, and many others."},
        {"question": "What does 'D-Day' refer to?",
         "options": ["A) Germany's surrender", "B) Allied invasion of Normandy", "C) Battle of Stalingrad", "D) Bombing of Hiroshima"], "answer": "B",
         "fact": "D-Day (June 6, 1944) was the massive Allied amphibious assault on Nazi-occupied France."},
        {"question": "Which country was NOT part of the Axis powers?",
         "options": ["A) Germany", "B) Japan", "C) France", "D) Italy"], "answer": "C",
         "fact": "France was occupied by Germany. The Axis powers were primarily Germany, Italy, and Japan."},
        {"question": "In what year did WW2 end?",
         "options": ["A) 1943", "B) 1944", "C) 1945", "D) 1946"], "answer": "C",
         "fact": "WW2 ended in 1945 — May 8 (V-E Day) in Europe, and September 2 (V-J Day) in the Pacific."},
        {"question": "Who was the British Prime Minister for most of WW2?",
         "options": ["A) Neville Chamberlain", "B) Clement Attlee", "C) Anthony Eden", "D) Winston Churchill"], "answer": "D",
         "fact": "Winston Churchill became PM in May 1940 and led Britain through most of the war."},
        {"question": "Which two Japanese cities were struck by atomic bombs in 1945?",
         "options": ["A) Tokyo and Osaka", "B) Hiroshima and Nagasaki", "C) Kyoto and Hiroshima", "D) Nagasaki and Tokyo"], "answer": "B",
         "fact": "The U.S. dropped atomic bombs on Hiroshima (Aug 6) and Nagasaki (Aug 9), 1945."},
        {"question": "What was the name of the German air force in WW2?",
         "options": ["A) Wehrmacht", "B) Kriegsmarine", "C) Luftwaffe", "D) SS"], "answer": "C",
         "fact": "The Luftwaffe was the German air force, led by Hermann Göring. It played a crucial role in the Battle of Britain."},
        {"question": "Who was the U.S. President when Japan attacked Pearl Harbor?",
         "options": ["A) Harry Truman", "B) Herbert Hoover", "C) Dwight Eisenhower", "D) Franklin D. Roosevelt"], "answer": "D",
         "fact": "FDR called December 7, 1941 'a date which will live in infamy' in his address to Congress."},
        {"question": "What does 'Nazi' stand for?",
         "options": ["A) National Zionist", "B) National Socialist German Workers' Party", "C) North Atlantic Zone Initiative", "D) None of the above"], "answer": "B",
         "fact": "'Nazi' is an abbreviation of 'Nationalsozialistische Deutsche Arbeiterpartei' — the party Hitler led."},
        {"question": "Which ocean was the Battle of the Atlantic fought in?",
         "options": ["A) Pacific Ocean", "B) Indian Ocean", "C) Atlantic Ocean", "D) Arctic Ocean"], "answer": "C",
         "fact": "The Battle of the Atlantic was the longest continuous military campaign, with German U-boats targeting Allied shipping."},
        {"question": "What was the name of Hitler's political autobiography?",
         "options": ["A) Das Kapital", "B) Mein Kampf", "C) Der Angriff", "D) Triumph des Willens"], "answer": "B",
         "fact": "'Mein Kampf' (My Struggle) was written by Hitler in prison in 1924 and outlined his political ideology."},
        {"question": "What country did Germany invade first to start WW2 in Europe?",
         "options": ["A) France", "B) Belgium", "C) Poland", "D) Czechoslovakia"], "answer": "C",
         "fact": "Germany invaded Poland on September 1, 1939, prompting Britain and France to declare war two days later."},
        {"question": "What was V-E Day?",
         "options": ["A) Victory in the Pacific", "B) Victory in Europe", "C) Victory at El Alamein", "D) Victory at Stalingrad"], "answer": "B",
         "fact": "V-E Day (Victory in Europe Day) was celebrated on May 8, 1945, after Germany's unconditional surrender."},
        {"question": "Which country switched sides during WW2, from Axis to Allied?",
         "options": ["A) Hungary", "B) Romania", "C) Italy", "D) Bulgaria"], "answer": "C",
         "fact": "Italy surrendered to the Allies in September 1943 after Mussolini was overthrown. It then declared war on Germany."},
        {"question": "Who led the Soviet Union during WW2?",
         "options": ["A) Lenin", "B) Khrushchev", "C) Beria", "D) Joseph Stalin"], "answer": "D",
         "fact": "Joseph Stalin ruled the USSR during WW2. The Soviet Union suffered an estimated 27 million deaths — the most of any nation."},
        {"question": "What infamous event occurred on November 9–10, 1938 in Germany?",
         "options": ["A) Invasion of Poland", "B) Kristallnacht (Night of Broken Glass)", "C) Reichstag Fire", "D) Munich Agreement"], "answer": "B",
         "fact": "Kristallnacht saw Nazi mobs destroy thousands of Jewish businesses and synagogues — a major escalation of persecution."},
        {"question": "What was the name of the Allied plan to liberate Western Europe?",
         "options": ["A) Operation Torch", "B) Operation Overlord", "C) Operation Market Garden", "D) Operation Barbarossa"], "answer": "B",
         "fact": "Operation Overlord was the codename for the 1944 Allied invasion of Nazi-occupied Western Europe, beginning on D-Day."},
        {"question": "What type of vehicle was a Sherman?",
         "options": ["A) Fighter plane", "B) Submarine", "C) Tank", "D) Bomber"], "answer": "C",
         "fact": "The M4 Sherman was the primary U.S. medium tank of WW2, used extensively in Europe and the Pacific."},
        {"question": "Which famous battle was fought in the North African desert?",
         "options": ["A) Battle of the Bulge", "B) Battle of El Alamein", "C) Battle of Britain", "D) Battle of Coral Sea"], "answer": "B",
         "fact": "The Battle of El Alamein (1942) in Egypt was a decisive Allied victory that halted the Axis advance."},
        {"question": "What were kamikaze pilots?",
         "options": ["A) Elite Japanese bomber crews", "B) Japanese pilots who flew suicide missions", "C) American fighter aces", "D) German night fighters"], "answer": "B",
         "fact": "Kamikaze (divine wind) pilots deliberately crashed their aircraft into Allied ships. Over 3,800 such missions were flown."},
        {"question": "Who was the Italian dictator and Axis leader during WW2?",
         "options": ["A) Victor Emmanuel III", "B) Pietro Badoglio", "C) Benito Mussolini", "D) Francesco Crispi"], "answer": "C",
         "fact": "Benito Mussolini founded Italian Fascism and ruled Italy from 1922. He was executed by Italian partisans in April 1945."},
        {"question": "Which sea battle stopped the Japanese advance toward Australia?",
         "options": ["A) Battle of Midway", "B) Battle of Leyte Gulf", "C) Battle of Coral Sea", "D) Battle of Philippine Sea"], "answer": "C",
         "fact": "The Battle of the Coral Sea (May 1942) halted Japan's southward advance, the first naval battle fought entirely by aircraft."},
        {"question": "What were the Nuremberg Trials?",
         "options": ["A) Nazi war crimes tribunals held after the war", "B) Trials of German scientists", "C) Court cases about reparations", "D) Trials of Nazi soldiers in the field"], "answer": "A",
         "fact": "The Nuremberg Trials (1945–46) prosecuted major Nazi leaders for war crimes and crimes against humanity."},
        {"question": "What was the Blitz?",
         "options": ["A) German ground offensive in France", "B) German bombing campaign against Britain", "C) Allied bombing of German cities", "D) German invasion of the Soviet Union"], "answer": "B",
         "fact": "The Blitz was Germany's sustained bombing campaign against British cities (Sept 1940–May 1941), killing over 40,000 civilians."},
        {"question": "Who commanded Allied forces during the D-Day invasion?",
         "options": ["A) George Patton", "B) Omar Bradley", "C) Douglas MacArthur", "D) Dwight Eisenhower"], "answer": "D",
         "fact": "General Dwight D. Eisenhower served as Supreme Commander of Allied Expeditionary Forces for the D-Day invasion."},
        {"question": "What did the acronym 'RAF' stand for?",
         "options": ["A) Royal Allied Forces", "B) Royal Air Force", "C) Rapid Attack Force", "D) Reich Air Fleet"], "answer": "B",
         "fact": "The Royal Air Force (RAF) defended Britain during the Battle of Britain, flying Spitfires and Hurricanes against the Luftwaffe."},
        {"question": "What was a U-boat?",
         "options": ["A) An American tank", "B) A German submarine", "C) A British warship", "D) A Japanese fighter plane"], "answer": "B",
         "fact": "U-boats (Unterseeboote) were German submarines that terrorized Allied shipping in the Atlantic."},
        {"question": "The Japanese attack on Pearl Harbor took place on what date?",
         "options": ["A) December 7, 1941", "B) September 1, 1939", "C) June 6, 1944", "D) August 6, 1945"], "answer": "A",
         "fact": "On December 7, 1941 at 7:48 AM Hawaiian time, Japan launched a surprise attack on the U.S. naval base at Pearl Harbor."},
        {"question": "What was the SS (Schutzstaffel)?",
         "options": ["A) Germany's air force", "B) Hitler's elite bodyguard turned massive military-police organization", "C) The German navy", "D) Germany's spy agency"], "answer": "B",
         "fact": "The SS grew from Hitler's bodyguard into a massive organization overseeing the Holocaust and elite military divisions."},
        {"question": "Where did Germany sign its unconditional surrender in 1945?",
         "options": ["A) Paris", "B) Berlin", "C) Reims, France", "D) London"], "answer": "C",
         "fact": "Germany signed its unconditional surrender at Reims, France on May 7, 1945, effective May 8 — celebrated as V-E Day."},
        {"question": "Which famous female spy worked for the French Resistance?",
         "options": ["A) Mata Hari", "B) Violette Szabo", "C) Eva Braun", "D) Leni Riefenstahl"], "answer": "B",
         "fact": "Violette Szabo was a British SOE agent who worked with the French Resistance. She was captured and executed at Ravensbrück."},
        {"question": "Which iconic image was captured after the Battle of Iwo Jima?",
         "options": ["A) Soldiers crossing the Rhine", "B) Marines raising the flag on Mount Suribachi", "C) MacArthur wading ashore", "D) Churchill at Yalta"], "answer": "B",
         "fact": "Joe Rosenthal's photo of Marines raising the flag on Iwo Jima's Mount Suribachi became one of the most iconic images of WW2."},
    ],

    # ══════════════════════════════════════════
    #  MEDIUM  (35 questions)
    # ══════════════════════════════════════════
    "medium": [
        {"question": "What was the code name for the German invasion of the Soviet Union?",
         "options": ["A) Operation Overlord", "B) Operation Barbarossa", "C) Operation Sea Lion", "D) Operation Market Garden"], "answer": "B",
         "fact": "Operation Barbarossa (June 22, 1941) was the largest military invasion in history — over 3 million Axis troops."},
        {"question": "The Battle of Midway (1942) was a turning point in which theater of war?",
         "options": ["A) Europe", "B) North Africa", "C) Pacific", "D) Mediterranean"], "answer": "C",
         "fact": "The Battle of Midway (June 4–7, 1942) crippled the Japanese navy and shifted the momentum in the Pacific to the Allies."},
        {"question": "What was the Enigma machine?",
         "options": ["A) A German tank", "B) A cipher device used to encode messages", "C) A type of fighter plane", "D) A German submarine"], "answer": "B",
         "fact": "Enigma was a German encryption machine. Its code was broken at Bletchley Park by Alan Turing and his team."},
        {"question": "Which battle is considered the largest tank battle in history?",
         "options": ["A) Battle of El Alamein", "B) Battle of the Bulge", "C) Battle of Kursk", "D) Battle of Stalingrad"], "answer": "C",
         "fact": "The Battle of Kursk (July–August 1943) involved over 6,000 tanks and ended Germany's offensive capability in the East."},
        {"question": "What was the Manhattan Project?",
         "options": ["A) Allied invasion of Italy", "B) Plan to liberate France", "C) U.S. program to develop the atomic bomb", "D) Strategic bombing of Germany"], "answer": "C",
         "fact": "The Manhattan Project secretly developed the first nuclear weapons, leading to the bombings of Hiroshima and Nagasaki."},
        {"question": "Which German general was known as 'The Desert Fox'?",
         "options": ["A) Erich von Manstein", "B) Erwin Rommel", "C) Heinz Guderian", "D) Wilhelm Keitel"], "answer": "B",
         "fact": "Erwin Rommel earned the nickname 'Desert Fox' for his brilliant tactics commanding the Afrika Korps in North Africa."},
        {"question": "What was the Holocaust?",
         "options": ["A) The bombing of Dresden", "B) Nazi Germany's systematic genocide of Jews and others", "C) The firebombing of Tokyo", "D) Stalin's purges of Soviet officers"], "answer": "B",
         "fact": "The Holocaust was the Nazi genocide that killed approximately 6 million Jews and millions of others."},
        {"question": "Operation Market Garden was an Allied attempt to cross which river?",
         "options": ["A) Rhine", "B) Seine", "C) Danube", "D) Elbe"], "answer": "A",
         "fact": "Operation Market Garden (Sept 1944) attempted to seize bridges over the Rhine in the Netherlands but failed at Arnhem."},
        {"question": "What was the Battle of the Bulge?",
         "options": ["A) The final Allied assault on Berlin", "B) Germany's last major offensive on the Western Front", "C) The Allied breakout from Normandy", "D) The battle for Monte Cassino"], "answer": "B",
         "fact": "The Battle of the Bulge (Dec 1944–Jan 1945) was Germany's last major Western offensive. It failed, exhausting Germany's final reserves."},
        {"question": "What was Germany's planned invasion of Britain called?",
         "options": ["A) Operation Barbarossa", "B) Operation Citadel", "C) Operation Sea Lion", "D) Operation Felix"], "answer": "C",
         "fact": "Operation Sea Lion was postponed indefinitely after the Luftwaffe failed to win the Battle of Britain."},
        {"question": "Which 1945 conference shaped post-war Europe's fate?",
         "options": ["A) Tehran Conference", "B) Casablanca Conference", "C) Yalta Conference", "D) Potsdam Conference"], "answer": "C",
         "fact": "The Yalta Conference (February 1945) between Roosevelt, Churchill, and Stalin shaped the post-war order and division of Europe."},
        {"question": "Who commanded British forces at the Battle of El Alamein?",
         "options": ["A) Harold Alexander", "B) Bernard Montgomery", "C) Claude Auchinleck", "D) Alan Brooke"], "answer": "B",
         "fact": "General Bernard 'Monty' Montgomery commanded the Eighth Army to victory at El Alamein in 1942."},
        {"question": "What was Bletchley Park?",
         "options": ["A) A WW2 RAF base", "B) Churchill's wartime bunker", "C) Britain's codebreaking center", "D) A prisoner of war camp"], "answer": "C",
         "fact": "Bletchley Park was Britain's secret codebreaking center where Alan Turing and others cracked the Enigma cipher."},
        {"question": "Which U.S. general was nicknamed 'Old Blood and Guts'?",
         "options": ["A) Omar Bradley", "B) Dwight Eisenhower", "C) George Patton", "D) Mark Clark"], "answer": "C",
         "fact": "General George S. Patton commanded the U.S. Third Army. His aggressive tactics were key to the breakout after D-Day."},
        {"question": "What was Operation Torch?",
         "options": ["A) Allied invasion of Sicily", "B) Allied invasion of North Africa", "C) Allied bombing of Germany", "D) Allied invasion of southern France"], "answer": "B",
         "fact": "Operation Torch (November 1942) was the Anglo-American invasion of Vichy French North Africa."},
        {"question": "Which German tank was considered the most powerful of WW2?",
         "options": ["A) Panzer IV", "B) Tiger I", "C) Tiger II (King Tiger)", "D) Panther"], "answer": "C",
         "fact": "The Tiger II (King Tiger) was the heaviest and most powerful German tank of WW2, with 185mm of frontal armor."},
        {"question": "What was the Lend-Lease Act?",
         "options": ["A) A U.S. plan to share atomic secrets with the UK", "B) A U.S. program to supply war materials to Allied nations", "C) A German-Soviet trade agreement", "D) A British plan to evacuate troops from Dunkirk"], "answer": "B",
         "fact": "The Lend-Lease Act (1941) allowed the U.S. to supply military aid to the Allies before entering the war, totaling $50 billion."},
        {"question": "What was the codename for the Allied invasion of Sicily in 1943?",
         "options": ["A) Operation Husky", "B) Operation Avalanche", "C) Operation Baytown", "D) Operation Shingle"], "answer": "A",
         "fact": "Operation Husky (July–August 1943) was the Allied invasion of Sicily, leading to the fall of Mussolini."},
        {"question": "Which country suffered the most total casualties in WW2?",
         "options": ["A) Germany", "B) United States", "C) Soviet Union", "D) China"], "answer": "C",
         "fact": "The Soviet Union suffered around 27 million total deaths — the highest of any nation in WW2."},
        {"question": "What was the evacuation of Allied troops from Dunkirk called?",
         "options": ["A) Operation Dynamo", "B) Operation Sealion", "C) Operation Compass", "D) Operation Crusader"], "answer": "A",
         "fact": "Operation Dynamo (May–June 1940) evacuated over 338,000 Allied troops from Dunkirk using military and civilian vessels."},
        {"question": "What was the German strategy of rapid military movement known as?",
         "options": ["A) Festung Europa", "B) Blitzkrieg", "C) Anschluss", "D) Lebensraum"], "answer": "B",
         "fact": "Blitzkrieg ('lightning war') combined fast-moving tanks, aircraft, and infantry to overwhelm enemies before they could react."},
        {"question": "Which Japanese admiral planned the attack on Pearl Harbor?",
         "options": ["A) Hideki Tojo", "B) Isoroku Yamamoto", "C) Chuichi Nagumo", "D) Soemu Toyoda"], "answer": "B",
         "fact": "Admiral Yamamoto planned Pearl Harbor. He was later killed when his plane was ambushed by U.S. fighters in 1943."},
        {"question": "What was the 'Phoney War'?",
         "options": ["A) The period after Dunkirk", "B) The early months of WW2 with little fighting in the West", "C) The time between Hiroshima and surrender", "D) The early German-Soviet alliance"], "answer": "B",
         "fact": "The Phoney War (Sept 1939–April 1940) was a period of little military action on the Western Front after war was declared."},
        {"question": "What was the primary role of the U.S. OSS during WW2?",
         "options": ["A) Organizing D-Day", "B) U.S. intelligence and special operations", "C) Managing POW camps", "D) Supplying food to Europe"], "answer": "B",
         "fact": "The Office of Strategic Services (OSS) was the U.S. wartime intelligence agency — the predecessor to the CIA."},
        {"question": "Which fighter aircraft was the backbone of the RAF during the Battle of Britain?",
         "options": ["A) Lancaster", "B) Hurricane", "C) Mosquito", "D) Typhoon"], "answer": "B",
         "fact": "The Hawker Hurricane actually shot down more German aircraft during the Battle of Britain than the more famous Spitfire."},
        {"question": "What was the name of the Nazi secret state police?",
         "options": ["A) Wehrmacht", "B) SD", "C) Gestapo", "D) Abwehr"], "answer": "C",
         "fact": "The Gestapo (Geheime Staatspolizei) was the official secret police of Nazi Germany, notorious for brutal interrogation."},
        {"question": "Who were the 'Big Three' Allied leaders of WW2?",
         "options": ["A) Churchill, Roosevelt, de Gaulle", "B) Churchill, Roosevelt, Stalin", "C) Truman, Churchill, Stalin", "D) Roosevelt, Stalin, Chiang Kai-shek"], "answer": "B",
         "fact": "The Big Three — Churchill (UK), Roosevelt (USA), and Stalin (USSR) — met at Tehran (1943) and Yalta (1945) to plan Allied strategy."},
        {"question": "The term 'Final Solution' referred to what Nazi policy?",
         "options": ["A) Post-war reconstruction of Germany", "B) The extermination of the Jewish people", "C) The invasion of the Soviet Union", "D) Germany's plan to surrender"], "answer": "B",
         "fact": "The 'Final Solution to the Jewish Question' was the Nazi plan for the genocide of the Jewish people — the Holocaust."},
        {"question": "What was the Maginot Line?",
         "options": ["A) A British naval blockade", "B) A French line of fortifications along the German border", "C) A Soviet defensive line", "D) Germany's western defensive border"], "answer": "B",
         "fact": "The Maginot Line was a massive French fortification system. Germany simply bypassed it through Belgium and the Ardennes."},
        {"question": "Who was the leader of Free France during WW2?",
         "options": ["A) Henri Pétain", "B) Pierre Laval", "C) Charles de Gaulle", "D) Maxime Weygand"], "answer": "C",
         "fact": "General Charles de Gaulle led the Free French Forces from London, rallying resistance against German occupation."},
        {"question": "What was the strategic importance of Malta during WW2?",
         "options": ["A) It was a U-boat base", "B) A key Allied naval and air base in the Mediterranean", "C) It was a prisoner of war camp", "D) It was used for atomic bomb testing"], "answer": "B",
         "fact": "Malta's strategic position disrupted Axis supply lines to North Africa. The island was awarded the George Cross for its resistance."},
        {"question": "What was the significance of the Battle of Britain (1940)?",
         "options": ["A) Germany conquered Britain", "B) The RAF defeated the Luftwaffe and prevented a German invasion", "C) Britain captured French North Africa", "D) British forces captured Rommel"], "answer": "B",
         "fact": "The RAF's victory in the Battle of Britain (July–Oct 1940) forced Hitler to abandon plans to invade Britain — his first major defeat."},
        {"question": "Which famous convoy route supplied the Soviet Union via the Arctic?",
         "options": ["A) Burma Road", "B) Hump Route", "C) Arctic Convoys", "D) Red Ball Express"], "answer": "C",
         "fact": "The Arctic Convoys sailed from Britain and the U.S. to Soviet ports through treacherous seas facing submarines and aircraft."},
        {"question": "What was the famous resistance network in occupied France called?",
         "options": ["A) Free French", "B) Maquis", "C) French Foreign Legion", "D) Vichy Guard"], "answer": "B",
         "fact": "The Maquis were rural French Resistance guerrilla fighters who sabotaged German operations and aided Allied forces."},
        {"question": "What was the Red Ball Express?",
         "options": ["A) A Soviet supply train to the front", "B) A U.S. truck convoy system supplying Allied forces after D-Day", "C) The British supply route to Malta", "D) A Japanese supply convoy in the Pacific"], "answer": "B",
         "fact": "The Red Ball Express was a massive U.S. truck convoy system that kept Allied armies supplied as they raced across France after D-Day."},
    ],

    # ══════════════════════════════════════════
    #  HARD  (35 questions)
    # ══════════════════════════════════════════
    "hard": [
        {"question": "What was the name of the Allied deception plan before D-Day?",
         "options": ["A) Operation Mincemeat", "B) Operation Fortitude", "C) Operation Bodyguard", "D) Operation Torch"], "answer": "B",
         "fact": "Operation Fortitude was a massive Allied deception to make Germany think the invasion would be at Pas-de-Calais, not Normandy."},
        {"question": "How many aircraft carriers did Japan lose at the Battle of Midway?",
         "options": ["A) 2", "B) 3", "C) 4", "D) 5"], "answer": "C",
         "fact": "Japan lost 4 fleet carriers (Akagi, Kaga, Sōryū, Hiryū) at Midway — a devastating blow they never fully recovered from."},
        {"question": "The Wannsee Conference (January 1942) was convened to coordinate what?",
         "options": ["A) The invasion of the USSR", "B) The 'Final Solution' — systematic extermination of Jews", "C) U-boat strategy in the Atlantic", "D) German economic planning"], "answer": "B",
         "fact": "The Wannsee Conference coordinated the logistics of the 'Final Solution to the Jewish Question' among senior Nazi officials."},
        {"question": "Which U.S. general commanded Allied forces in the Philippines before the fall of Bataan?",
         "options": ["A) George Patton", "B) Dwight Eisenhower", "C) Douglas MacArthur", "D) Omar Bradley"], "answer": "C",
         "fact": "MacArthur commanded Allied forces in the Philippines. He vowed 'I shall return' when ordered to evacuate to Australia."},
        {"question": "The Molotov–Ribbentrop Pact was a non-aggression treaty between which two countries?",
         "options": ["A) USSR and Japan", "B) Germany and Italy", "C) USSR and Germany", "D) Italy and Japan"], "answer": "C",
         "fact": "Signed in August 1939, the Pact secretly divided Eastern Europe between the USSR and Nazi Germany."},
        {"question": "Which German battleship was sunk by the Royal Navy in May 1941?",
         "options": ["A) Tirpitz", "B) Graf Spee", "C) Scharnhorst", "D) Bismarck"], "answer": "D",
         "fact": "The Bismarck sank HMS Hood before being hunted down and sunk by the Royal Navy on May 27, 1941."},
        {"question": "What was the approximate death toll of the Battle of Stalingrad?",
         "options": ["A) 100,000", "B) 500,000", "C) 800,000", "D) Nearly 2 million"], "answer": "D",
         "fact": "Stalingrad (Aug 1942–Feb 1943) was the deadliest battle in history with an estimated 1.8–2 million total casualties."},
        {"question": "Which codename covered the invasion of Okinawa?",
         "options": ["A) Operation Downfall", "B) Operation Cartwheel", "C) Operation Iceberg", "D) Operation Detachment"], "answer": "C",
         "fact": "Operation Iceberg (April–June 1945) was the invasion of Okinawa — the largest amphibious assault in the Pacific War."},
        {"question": "What was the 'Wolf Pack' tactic used by German U-boats?",
         "options": ["A) A lone submarine stalking ships at night", "B) Groups of submarines coordinating attacks on Allied convoys", "C) U-boats escorting German surface ships", "D) Submarines laying mines in harbors"], "answer": "B",
         "fact": "Wolf Pack (Rudeltaktik) tactics involved multiple U-boats surrounding and attacking Allied convoys simultaneously."},
        {"question": "Which German field marshal surrendered at Stalingrad?",
         "options": ["A) Heinz Guderian", "B) Erich von Manstein", "C) Friedrich Paulus", "D) Gerd von Rundstedt"], "answer": "C",
         "fact": "Field Marshal Friedrich Paulus surrendered his Sixth Army at Stalingrad in February 1943 — the first German field marshal to do so."},
        {"question": "What secret program turned German spies into double agents?",
         "options": ["A) Operation Ultra", "B) The Double Cross System (XX)", "C) Operation Mincemeat", "D) The Magic Program"], "answer": "B",
         "fact": "The Double Cross System (XX) turned virtually every German spy in Britain into a double agent feeding false information to Germany."},
        {"question": "What was 'Operation Mincemeat'?",
         "options": ["A) The bombing of Dresden", "B) A British deception using a fake corpse carrying false invasion plans", "C) The assassination attempt on Hitler", "D) The German plan to mine British harbors"], "answer": "B",
         "fact": "Operation Mincemeat planted fake documents on a corpse disguised as a British officer to mislead Germany about the Allied invasion of Sicily."},
        {"question": "What was the German 88mm gun primarily used as in WW2?",
         "options": ["A) Anti-aircraft gun only", "B) Anti-tank gun only", "C) Both anti-aircraft and anti-tank gun", "D) Artillery support gun only"], "answer": "C",
         "fact": "The legendary '88' was originally anti-aircraft, but proved devastatingly effective against Allied armor."},
        {"question": "In what year did Japan invade Manchuria, beginning its path to WW2?",
         "options": ["A) 1929", "B) 1931", "C) 1933", "D) 1937"], "answer": "B",
         "fact": "Japan invaded Manchuria in September 1931, establishing the puppet state Manchukuo — starting Japanese imperial expansion."},
        {"question": "Which resistance fighter led the Warsaw Ghetto Uprising?",
         "options": ["A) Oskar Schindler", "B) Mordecai Anielewicz", "C) Janusz Korczak", "D) Szmul Zygielbojm"], "answer": "B",
         "fact": "Mordecai Anielewicz commanded the Warsaw Ghetto Uprising in April 1943 — the largest single Jewish revolt against the Nazis."},
        {"question": "Who was the highest-scoring fighter pilot in history?",
         "options": ["A) Hans-Joachim Marseille", "B) Adolf Galland", "C) Erich Hartmann", "D) Werner Mölders"], "answer": "C",
         "fact": "Erich Hartmann flew for the Luftwaffe and scored 352 aerial victories — more than any other pilot in history."},
        {"question": "The 'Rape of Nanking' occurred during Japan's invasion of which country?",
         "options": ["A) Korea", "B) China", "C) Philippines", "D) Manchuria"], "answer": "B",
         "fact": "The Nanking Massacre (December 1937) involved widespread atrocities by Japanese forces against Chinese civilians."},
        {"question": "What was the British SOE?",
         "options": ["A) Special Operations Executive — conducting espionage and sabotage", "B) Strategic Offensive Establishment — bomber command", "C) Southern Operations Europe", "D) Senior Officers' Exchange — allied liaison"], "answer": "A",
         "fact": "The SOE (Special Operations Executive) was created by Churchill to 'set Europe ablaze' through resistance networks and sabotage."},
        {"question": "What was the 'Doolittle Raid'?",
         "options": ["A) The first U.S. bombing of Berlin", "B) The first U.S. air raid on Tokyo", "C) The RAF's first 1,000-bomber raid", "D) The U.S. bombing of Ploesti oil fields"], "answer": "B",
         "fact": "The Doolittle Raid (April 18, 1942) saw 16 B-25 bombers launched from USS Hornet to bomb Tokyo, boosting U.S. morale."},
        {"question": "What was the Tripartite Pact?",
         "options": ["A) Alliance between USA, UK, and USSR", "B) Treaty of alliance between Germany, Italy, and Japan", "C) Non-aggression pact between Germany and the USSR", "D) Agreement between Allies on post-war borders"], "answer": "B",
         "fact": "The Tripartite Pact (September 1940) formally allied Germany, Italy, and Japan as the Axis powers."},
        {"question": "Which German general devised the plan that led to the Fall of France in 1940?",
         "options": ["A) Erwin Rommel", "B) Erich von Manstein", "C) Heinz Guderian", "D) Gerd von Rundstedt"], "answer": "B",
         "fact": "Erich von Manstein devised the Sichelschnitt (Sickle Cut) plan — attacking through the Ardennes to encircle Allied forces in Belgium."},
        {"question": "What was the V-2 rocket?",
         "options": ["A) A German jet fighter", "B) A British anti-aircraft missile", "C) The world's first long-range ballistic missile", "D) A German dive bomber"], "answer": "C",
         "fact": "The V-2 was the world's first long-range ballistic missile, developed by Wernher von Braun. Over 3,000 were fired at Allied targets."},
        {"question": "At which conference did the Allies demand Germany's 'unconditional surrender'?",
         "options": ["A) Tehran", "B) Yalta", "C) Casablanca", "D) Potsdam"], "answer": "C",
         "fact": "At the Casablanca Conference (January 1943), Roosevelt and Churchill declared they would accept nothing less than unconditional surrender."},
        {"question": "What was the German elite airborne unit that captured Crete in 1941?",
         "options": ["A) Waffen-SS Leibstandarte", "B) 7th Flieger Division (Fallschirmjäger)", "C) Grossdeutschland Division", "D) Herman Göring Division"], "answer": "B",
         "fact": "The Battle of Crete (May 1941) was the first major airborne invasion in history, but German paratroopers suffered such losses that Hitler never launched another."},
        {"question": "What was the U.S. 'Ghost Army'?",
         "options": ["A) Night-operations infantry unit", "B) A tactical deception unit using fake equipment and radio signals", "C) Special forces unit for assassinations", "D) The unit that liberated Paris"], "answer": "B",
         "fact": "The 23rd Headquarters Special Troops ('Ghost Army') used inflatable tanks, fake radio traffic, and sound trucks to deceive the Germans."},
        {"question": "What was the German offensive codename that became the Battle of the Bulge?",
         "options": ["A) Autumn Mist only", "B) Watch on the Rhine only", "C) Operation Greif", "D) Both 'Watch on the Rhine' and 'Autumn Mist' were used"], "answer": "D",
         "fact": "The offensive was named 'Wacht am Rhein' (Watch on the Rhine) as a cover name, and 'Herbstnebel' (Autumn Mist) as the actual attack plan."},
        {"question": "What was significant about the Ploesti oil fields targeted by Allied bombers?",
         "options": ["A) They supplied roughly a third of all Axis oil", "B) They were Romania's capital", "C) They were a major synthetic rubber producer", "D) They were a key Axis port facility"], "answer": "A",
         "fact": "The Ploesti oil fields supplied roughly a third of all Axis oil. Operation Tidal Wave (1943) sent 177 B-24s at low level, losing 54 aircraft."},
        {"question": "Which Japanese admiral was ambushed and killed by U.S. P-38 fighters in 1943?",
         "options": ["A) Chuichi Nagumo", "B) Isoroku Yamamoto", "C) Soemu Toyoda", "D) Jisaburo Ozawa"], "answer": "B",
         "fact": "Admiral Yamamoto was killed on April 18, 1943 after U.S. codebreakers intercepted his travel schedule — Operation Vengeance."},
        {"question": "What was the role of the Einsatzgruppen on the Eastern Front?",
         "options": ["A) Elite tank formations", "B) Mobile killing squads that murdered Jews and others behind German lines", "C) Pioneer (engineering) units", "D) Supply and logistics units"], "answer": "B",
         "fact": "The Einsatzgruppen were SS mobile death squads that massacred over 1.5 million Jews and others by shooting on the Eastern Front."},
        {"question": "What was the name of the large Soviet counter-offensive that encircled Germans at Stalingrad?",
         "options": ["A) Operation Bagration", "B) Operation Uranus", "C) Operation Mars", "D) Operation Saturn"], "answer": "B",
         "fact": "Operation Uranus (November 1942) was a massive Soviet pincer attack that encircled the German Sixth Army at Stalingrad."},
        {"question": "Which battle is considered the largest naval battle in history?",
         "options": ["A) Battle of Midway", "B) Battle of Coral Sea", "C) Battle of Leyte Gulf", "D) Battle of Philippine Sea"], "answer": "C",
         "fact": "The Battle of Leyte Gulf (October 1944) was the largest naval battle in history, involving 370 Allied and 67 Japanese warships."},
        {"question": "What was the Soviet Union's massive offensive in 1944 that destroyed Army Group Centre?",
         "options": ["A) Operation Uranus", "B) Operation Bagration", "C) Operation Saturn", "D) Operation Kutuzov"], "answer": "B",
         "fact": "Operation Bagration (June–August 1944) was one of the most decisive Soviet offensives of WW2, destroying the German Army Group Centre."},
        {"question": "What was the significance of the Ardennes in both 1940 and 1944?",
         "options": ["A) Major Allied amphibious landings both times", "B) Germany launched surprise offensives through the 'impassable' forest both times", "C) Location of major air battles both years", "D) Allied forces crossed the Rhine there both times"], "answer": "B",
         "fact": "Germany surprised the Allies by attacking through the Ardennes forest in both 1940 (Fall of France) and 1944 (Battle of the Bulge)."},
        {"question": "What German program produced the V-1 flying bomb and V-2 ballistic missile?",
         "options": ["A) Secret jet aircraft development", "B) The Vergeltungswaffe (Vengeance Weapon) program", "C) The German atomic bomb program", "D) Chemical weapons stockpiling"], "answer": "B",
         "fact": "The Vergeltungswaffe program produced vengeance weapons that terrorized British cities in 1944–45."},
        {"question": "Which Allied deception used General Patton to command a fake army?",
         "options": ["A) Operation Mincemeat", "B) Operation Fortitude South (FUSAG)", "C) Operation Bodyguard", "D) Operation Quicksilver"], "answer": "B",
         "fact": "Operation Fortitude South used Patton as the supposed commander of the fictional FUSAG to convince Germany that D-Day would be at Pas-de-Calais."},
    ],
}

# ─────────────────────────────────────────────
#  RANK SYSTEM
# ─────────────────────────────────────────────
def get_rank(score, total):
    pct = (score / total) * 100
    if pct == 100:   return ("Supreme Commander 🌟", Color.YELLOW + Color.BOLD)
    elif pct >= 85:  return ("General 🎖️",           Color.YELLOW)
    elif pct >= 70:  return ("Colonel 🦅",            Color.CYAN)
    elif pct >= 55:  return ("Captain ⚔️",            Color.GREEN)
    elif pct >= 40:  return ("Sergeant 🪖",           Color.BLUE)
    elif pct >= 25:  return ("Corporal 🔰",           Color.MAGENTA)
    else:            return ("Private 🥾",            Color.RED)

# ─────────────────────────────────────────────
#  UI HELPERS
# ─────────────────────────────────────────────
def print_banner():
    clear()
    print(c("""
╔══════════════════════════════════════════════════╗
║   ██╗    ██╗██╗    ██╗██████╗     ██████╗        ║
║   ██║    ██║██║    ██║╚════██╗   ██╔═══██╗       ║
║   ██║ █╗ ██║██║ █╗ ██║  ███╔╝   ██║   ██║       ║
║   ██║███╗██║██║███╗██║██╔══╝    ██║▄▄ ██║       ║
║   ╚███╔███╔╝╚███╔███╔╝███████╗  ╚██████╔╝       ║
║    ╚══╝╚══╝  ╚══╝╚══╝ ╚══════╝   ╚══▀▀═╝        ║
║    HISTORY QUIZ  🎖️  105 Questions — Are you ready?  ║
╚══════════════════════════════════════════════════╝
""", Color.YELLOW, Color.BOLD))

def print_separator():
    print(c("─" * 52, Color.MAGENTA))

def countdown(seconds=3):
    print()
    for i in range(seconds, 0, -1):
        print(c(f"  Starting in {i}...", Color.CYAN), end="\r")
        time.sleep(1)
    print()

def ask_question(q, number, total, time_limit):
    print_separator()
    print(c(f"  Question {number}/{total}", Color.CYAN, Color.BOLD))
    print()
    print(c(f"  {q['question']}", Color.WHITE, Color.BOLD))
    print()
    for opt in q["options"]:
        print(c(f"    {opt}", Color.CYAN))
    print()

    start = time.time()
    try:
        answer = input(c(f"  ⏱  You have {time_limit}s → Your answer (A/B/C/D): ", Color.YELLOW)).strip().upper()
    except KeyboardInterrupt:
        return None, 0

    elapsed = time.time() - start
    if time_limit - elapsed <= 0:
        print(c("\n  ⏰ Time's up!", Color.RED, Color.BOLD))
        return None, 0

    return answer, time_limit - elapsed

def show_result(correct, user_answer, correct_answer, fact):
    if correct:
        print(c("\n  ✅ CORRECT!", Color.GREEN, Color.BOLD))
    else:
        label = "Time's up!" if user_answer is None else "Wrong!"
        print(c(f"\n  ❌ {label} The answer was {correct_answer}.", Color.RED, Color.BOLD))
    print(c(f"\n  📜 Did you know? {fact}", Color.MAGENTA))
    print()
    input(c("  Press Enter to continue...", Color.CYAN))

def show_final_score(score, total, difficulty, time_taken):
    rank, rank_color = get_rank(score, total)
    pct = int((score / total) * 100)
    clear()
    print_separator()
    print(c("\n  ════ MISSION DEBRIEF ════\n", Color.YELLOW, Color.BOLD))
    print(c(f"  Difficulty  : {difficulty.upper()}", Color.CYAN))
    print(c(f"  Score       : {score} / {total}  ({pct}%)", Color.WHITE, Color.BOLD))
    print(c(f"  Time taken  : {int(time_taken)}s", Color.WHITE))
    print()
    print(c(f"  Your Rank   : {rank}", rank_color, Color.BOLD))
    print()
    filled = int((score / total) * 30)
    bar = "█" * filled + "░" * (30 - filled)
    print(c(f"  [{bar}]", Color.GREEN if pct >= 60 else Color.RED))
    print()
    print_separator()

# ─────────────────────────────────────────────
#  MENUS
# ─────────────────────────────────────────────
def choose_difficulty():
    print(c("\n  Choose your difficulty:\n", Color.WHITE, Color.BOLD))
    print(c("    [1] 🟢 Easy    — New to WW2 history?       (35 questions available)", Color.GREEN))
    print(c("    [2] 🟡 Medium  — History enthusiast?       (35 questions available)", Color.YELLOW))
    print(c("    [3] 🔴 Hard    — WW2 expert?               (35 questions available)", Color.RED))
    print(c("    [4] 🎲 Random  — Mix of all difficulties!  (105 questions available)", Color.CYAN))
    print()
    while True:
        choice = input(c("  Your choice (1-4): ", Color.YELLOW)).strip()
        if   choice == "1": return "easy",   30
        elif choice == "2": return "medium", 25
        elif choice == "3": return "hard",   20
        elif choice == "4": return "random", 25
        else: print(c("  Please enter 1, 2, 3, or 4.", Color.RED))

def choose_question_count(max_available):
    candidates = [5, 10, 15, 20, 25, 30, 35]
    options = sorted(set(n for n in candidates if n <= max_available) | {max_available})
    opts_str = " / ".join(str(n) for n in options)
    print(c(f"\n  How many questions? ({opts_str}): ", Color.YELLOW), end="")
    while True:
        choice = input().strip()
        if choice.isdigit() and int(choice) in options:
            return int(choice)
        print(c(f"  Please pick from: {opts_str}: ", Color.RED), end="")

# ─────────────────────────────────────────────
#  MAIN GAME LOOP
# ─────────────────────────────────────────────
def play_game():
    print_banner()
    name = input(c("  Enter your name, soldier: ", Color.CYAN)).strip() or "Soldier"
    print(c(f"\n  Welcome, {name}! Let's test your WW2 knowledge.\n", Color.GREEN, Color.BOLD))

    difficulty, time_limit = choose_difficulty()

    if difficulty == "random":
        pool = []
        for d in ["easy", "medium", "hard"]:
            pool.extend(QUESTIONS[d])
    else:
        pool = QUESTIONS[difficulty][:]

    random.shuffle(pool)
    num_questions = choose_question_count(len(pool))
    selected = pool[:num_questions]

    print(c(f"\n  {num_questions} questions — {time_limit}s each — Good luck!\n", Color.MAGENTA))
    countdown(3)

    score = 0
    game_start = time.time()

    for i, q in enumerate(selected, 1):
        clear()
        print(c(f"\n  🎖️  WW2 QUIZ  |  {name}  |  Score: {score}/{i-1}  |  {difficulty.upper()}\n", Color.YELLOW))
        user_answer, _ = ask_question(q, i, num_questions, time_limit)
        correct = user_answer == q["answer"]
        if correct:
            score += 1
        show_result(correct, user_answer, q["answer"], q["fact"])

    show_final_score(score, num_questions, difficulty, time.time() - game_start)

    again = input(c("  Play again? (y/n): ", Color.CYAN)).strip().lower()
    if again == "y":
        play_game()
    else:
        print(c(f"\n  Thanks for playing, {name}! Stay curious about history. 🎖️\n", Color.YELLOW, Color.BOLD))

# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print(c("\n\n  Game interrupted. See you on the battlefield!\n", Color.YELLOW))
