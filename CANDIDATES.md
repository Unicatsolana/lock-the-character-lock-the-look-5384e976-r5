# Candidates — Lock the Character, Lock the Look

Bounty: slug u-jackxyz72-lock-the-character-lock-the-look-5384e976,
deadline 2026-12-15T12:00Z, paid 1 of ~18,320, blind judged.
Output: formula text, max 1000 chars, main.py writes /output/entry.txt
or argv[1]. Stdlib only, deterministic.

Judge order (weights used for scoring): character consistency 30,
sound + lip-sync 20, visual quality 15, reusability 15, clarity 10,
beginner creator 10. Total 100.

## A. Three cards, pasted verbatim (character / shot / sound)

Character card fixed once with hex colors, age, face marks, outfit,
one hero reference image attached to every generation. Shot card
changes one action only, carries a negative lock. Sound card fixes
one voice ID, line length, loudness, lip-sync pass. Reject rule at
the end. Concrete numbers: reference strength, seed rule, words per
line, clip seconds, dB target. One worked example shot. No-LoRA
fallback in one line.

Scores: consistency 28, sound 18, visual 13, reusability 14,
clarity 9, beginner 9. Total 91.

Weak spot: 1000 chars is tight. Example shot and fallback fight the
sound card for space. Beginner may not know what reference strength
means, so each number needs a plain label next to it.

## B. LoRA training recipe

Train 20-30 images, caption every image with the same trigger word,
fixed steps and learning rate, then generate with the LoRA at a set
weight. Strong face lock after training.

Scores: consistency 27, sound 6, visual 13, reusability 11,
clarity 6, beginner 3. Total 66.

Weak spot: sound and lip-sync get almost no room, training scares a
beginner, and many video tools take a reference image, not a LoRA.
Fails the second judge criterion by design.

## C. Seed + prompt template only

One seed, one prompt skeleton with slots for action and place,
negative prompt list. Short, easy to copy.

Scores: consistency 14, sound 8, visual 10, reusability 12,
clarity 9, beginner 9. Total 62.

Weak spot: same seed does not hold a face across poses, outfits, or
tools. No hero image, no voice lock. Reads like every generic entry
in a field of ~18,320.

## D. Shoot once, edit forever (real footage base)

Film or generate one master clip, then reuse the same frames with
new backgrounds, captions, and dubbed lines. Face never changes
because the pixels never change.

Scores: consistency 29, sound 12, visual 8, reusability 7,
clarity 7, beginner 5. Total 68.

Weak spot: visual quality caps out fast, every video looks like the
last one, new actions are impossible. Lip-sync on dubbed lines is
the weakest part.

## E. Character bible, long form

Full sheet: backstory, wardrobe table, color palette, do/don't
list, voice notes, export settings. Thorough, printable.

Scores: consistency 24, sound 14, visual 11, reusability 12,
clarity 5, beginner 4. Total 70.

Weak spot: 1000 chars cuts the bible to a stub. Beginner reads a
checklist instead of copying three blocks. Clarity dies first.

## Pick

A, at 91. It is the only angle that scores on all six criteria at
once. Draft v1 keeps the three cards, the reject rule, the example
shot, and the no-LoRA fallback. Watch two things in testing:
character count under 1000 with room to spare, and whether the
sound card keeps its numbers when space gets tight.
