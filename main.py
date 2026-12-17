"""Explain Your Job to Grandma in One Line.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
Judge criteria, most important first:
  1. One sentence explaining a modern job in plain words grandma gets,
     with a laugh built in; the job must be clear by the end.
  2. Makes grandma laugh out loud on one read.
  3. Relatable everyday / kitchen-table comparison.
  4. Original angle, not the first obvious pun.
  5. Economical: at most 25 words, no jargon, job still recognisable.

Sixteen candidates, scored in that exact order (Clear/Laugh/Relatable/
Original/Economical, each out of 5). Lessons from tulisan-lucu.md applied:
kill the first three obvious ideas, stack two techniques, put the funniest
word last, keep it 12-22 words, and give the twist a concrete cost or
absurdity a grandma can picture at her kitchen table.

 1. Influencer, soup        5/5/5/4/5 = 24
    "Grandma, I'm an influencer: companies pay me to hold their soup on
     camera and act surprised it tastes like soup."
    Paid endorsement + kitchen staple + the punch word is the last word.
 2. AI trainer, slipper     5/5/4/5/4 = 23
    "Grandma, I train AI: I show a robot ten thousand cats until it stops
     calling your slippers a small, angry dog."
    Fresh and visual, but "AI" is jargon grandma must translate to robot.
 3. Cybersecurity, doors    5/4/5/4/5 = 23
    "Grandma, I'm in cybersecurity: I lock a million invisible doors, then
     spend Fridays begging coworkers not to prop them open."
    Crystal clear and relatable; the laugh is a knowing smile, not a snort.
 4. Product manager, dinner 4/5/5/4/4 = 22
    "Grandma, I'm a product manager: I don't build the chair, cook the
     soup, or own the restaurant, but everyone asks me why dinner's late."
    Rule of three plus blame, but the job is defined by what it is not.
 5. Data analyst, ice cream 5/4/5/3/5 = 22
    "Grandma, I'm a data analyst: I study ten thousand grocery receipts to
     prove people buy more ice cream when it's hot."
    Anti-climax works, yet the obvious-findings joke is well worn.
 6. Esports coach, greens   5/4/5/4/4 = 22
    "Grandma, I'm an esports coach: I teach grown men to win video-game
     battles, then remind them to eat vegetables and go outside."
    Grandma's own values as the punch; "esports" needs the explanation.
 7. Prompt engineer, robot  4/5/4/4/4 = 21
    "Grandma, I'm a prompt engineer: I get paid to ask a very clever robot
     politely, because yelling at it makes it confidently stupid."
    "Confidently stupid" lands, but the job title itself is pure jargon.
 8. Social-media manager    5/4/4/3/5 = 21
    "Grandma, I'm a social-media manager: I get paid to start arguments
     online, then politely ask everyone to calm down."
    Clean reversal; the field will be full of near-identical versions.
 9. UX designer, red button 4/4/4/5/4 = 21
    "Grandma, I'm a UX designer: I move the big red button an inch left so
     strangers stop pressing the delete-everything button."
    Specific and fresh, but "UX" hides the job until the button explains it.
10. Content moderator       4/4/5/4/4 = 21
    "Grandma, I'm a content moderator: I spend all day taking dirty
     pictures off the internet's family fridge before the children see."
    Kitchen image is strong; the metaphor slightly blurs the real job.
11. Cloud engineer          4/4/5/3/4 = 20
    "Grandma, I'm a cloud engineer: I guard everyone's photo albums in a
     rented warehouse and get blamed when the roof leaks."
    Relatable, but warehouse-for-cloud is the first idea everyone has.
12. Livestreamer            5/3/4/3/5 = 20
    "Grandma, I'm a livestreamer: thousands watch me play games in my
     bedroom, and somehow I'm the one who must entertain them."
    Clear, mild laugh, familiar angle.
13. Podcast host            5/4/4/3/5 = 21
    "Grandma, I'm a podcast host: I talk into a microphone for an hour and
     strangers pay to hear me finish sentences they could finish."
    Wordy tail; the punch arrives before the last word.
14. Drone delivery pilot    5/3/5/3/5 = 21
    "Grandma, I fly delivery drones: I bring strangers their pizza by
     remote control and still get blamed when it's cold."
    Visual and clear; laugh is gentle, angle is the obvious one.
15. Telehealth nurse        5/4/5/3/4 = 21
    "Grandma, I'm a telehealth nurse: I visit patients through their
     television and tell grandpas to show me the sore knee, not the cat."
    Warm and relatable; the cat beat is cute rather than a big laugh.
16. Virtual assistant       5/4/5/3/5 = 22
    "Grandma, I'm a virtual assistant: I run a busy man's whole calendar
     from my kitchen table, and he still asks where he is."
    Kitchen-table literalism is nice; the boss joke is familiar.

Pairwise, criteria in order (first difference decides unless a later one
differs by much more):
- Semifinal A: 1 vs 2. Both clear and funny; 1 wins on criterion 3,
  soup-and-camera needs no translation, while 2 asks grandma to convert
  "AI" into "robot" before the slipper lands. 2 is more original
  (criterion 4) but not by enough to overturn 2 and 3.
- Semifinal B: 3 vs 4. 4 is funnier, but 3 wins criterion 1 outright:
  locking doors IS the job, while 4 never says what a product manager
  actually does. Clarity outranks laugh in the brief.
- Final: 1 vs 3. Equal clarity; 1 wins criterion 2, the paid-soup
  surprise is a laugh on one read, the propped door is recognition.
- Third place: 2 vs 4. 2 names and shows the job; 4 only circles it.

Polish pass on the top four (tighten, sharpen the last word, cut jargon):
 1a. "...soup companies pay me to taste their soup on camera and act
      shocked that it tastes like soup." (soup x3, rule of three)
 1b. "...companies pay me to hold their soup up to a camera and act
      amazed it tastes exactly like soup." ("exactly" sharpens the gag)
 2a. "Grandma, I teach robots: I show one ten thousand cat photos, and it
      still thinks your slipper is a dog." (jargon gone, punch last)
 3a. "...I lock a million invisible doors, then beg my coworkers not to
      leave the keys under the mat." (mat beats Fridays for grandma)
 4a. "...I don't cook, serve, or own the restaurant, but when dinner is
      late, everyone looks at me." (shorter, blame lands last)

Final polish, head to head among the four polished lines:
- 1a vs 1b: tasting beats holding. An influencer really does taste on
  camera, so the setup is honest, and "shocked" is a bigger, sillier
  reaction than "amazed". The triple "soup ... soup ... soup" is a
  rule of three hiding inside one sentence: the word keeps coming back
  exactly like the paid posts do, and the third landing is the punch.
- 1a vs 2a: 2a is the most original line here and the slipper-dog image
  is adorable, but "I teach robots" never quite names a recognisable
  modern job, and its laugh is a warm chuckle. 1a names the job in word
  four, shows the work (taste on camera for pay), and the absurdity --
  being paid to act shocked that soup tastes like soup -- needs zero
  explanation. On the brief's order, clarity ties, laugh decides, and
  the kitchen-table relatability of soup beats the slipper.
- 1a vs 3a: 3a is the clearest explanation of the four and the keys
  under the mat is a perfect grandma image, but it earns a knowing nod
  rather than a laugh out loud. Criterion 2 outranks that comfort.
- 1a vs 4a: 4a gets the blame laugh, yet still defines the job only by
  negation; a grandma could finish it unsure what the person does all
  day. 1a leaves no such gap.

Final wording choices, word by word:
- "Grandma," opens in her kitchen, not in an office; the whole line is
  spoken to her, which is what the brief asks for.
- "I'm an influencer" names the modern job immediately, before any
  joke, so criterion 1 and criterion 5 are satisfied up front and the
  rest of the sentence is free to be funny.
- "soup companies pay me" puts the money in early: the stakes lever
  from tulisan-lucu.md. She is not tasting soup for love; she is paid,
  and that is what makes the acting absurd rather than merely odd.
- "to taste their soup on camera" is the literal job description in
  six plain words -- no jargon, nothing to translate, and a picture
  grandma can see: a person, a bowl, a camera.
- "and act shocked" is the turn. "Act" admits the performance, and
  "shocked" overshoots any honest reaction to soup, which sets the
  trap the last clause springs.
- "it tastes like soup" springs it with the plainest possible truth.
  The funniest word is the last word, the sentence ends the instant
  the laugh lands, and there is no explaining tail to dilute it.
- Economy check: 21 words, one sentence, no industry jargon, and the
  job is still perfectly recognisable after the joke is told. Every
  word serves setup or punch; deleting any one of them breaks either
  the explanation or the gag, which is the delivery test.
- Reread test: the line stays funny once known, because the comedy is
  structural -- paid shock at soup tasting like soup -- not a surprise
  that evaporates. The triple repetition even improves on rereading.

Final entry (21 words, one sentence):
"Grandma, I'm an influencer: soup companies pay me to taste their soup
on camera and act shocked it tastes like soup."
"""

import os

ENTRY = (
    "Grandma, I'm an influencer: soup companies pay me to taste their "
    "soup on camera and act shocked it tastes like soup."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
