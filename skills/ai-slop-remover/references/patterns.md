# Patterns to look for

Each entry gives the pattern, an example, a fix, and when to leave it alone. The examples are invented, and they are not a list of banned words. Fashionable words change with each model, so look for the pattern.

## Contents

1. [Empty content](#1-empty-content)
2. [Unsupported or inflated claims](#2-unsupported-or-inflated-claims)
3. [Sentences written for effect](#3-sentences-written-for-effect)
4. [Word choice](#4-word-choice)
5. [Structure and formatting](#5-structure-and-formatting)
6. [Chat and draft leftovers](#6-chat-and-draft-leftovers)
7. [What does not count as slop](#7-what-does-not-count-as-slop)
8. [Claims to question](#8-claims-to-question)
9. [Slop to leave](#9-slop-to-leave)

## 1. Empty content

Look for these first, because they waste the most of the reader's time.

**Warm-up opening.** The text announces its topic or the state of the world before it starts.
- "Communication is a vital part of any team. When it comes to standups, timing matters." → Start at the first sentence about this team's standups.
- Leave it when the background is news to the reader.

**Stock email opener.** The first line of a message could go to anyone: "I hope this email finds you well", "I wanted to reach out to touch base".
- "Hi Dev, I hope this message finds you well. I wanted to reach out to ask about the May invoice." → "Hi Dev, I'm writing to ask about the May invoice."
- Leave the greeting itself, thanks, and a wish about something in this reader's life: "I hope your knee is healing."
- Leave regional and second-language courtesies, such as "Respected Madam", "kindly" or "do the needful", because they are manners in that English.

**Restated ending.** A closing paragraph repeats the body or adds a hopeful line about the future.
- "In conclusion, by following these steps you can look forward to a smoother release." → Delete.
- Leave a summary that a long document's reader will use on its own.

**Saying it twice.** The second sentence repeats the first in other words, or explains what the reader has already understood.
- "The job runs nightly. This means it executes once every night." → "The job runs nightly."
- Leave repetition that serves as a warning or a refrain.

**Vague benefit.** A claim names no who, what or how much.
- "The update improves efficiency across key workflows." → Use the detail if the text gives it elsewhere. Otherwise cut the sentence, or keep a plain version and ask the author which workflow and by how much.

**Commentary tail.** A clause or a short sentence is hung on the end to tell the reader what the fact means. It often starts with an "-ing" verb, "which is" or "that is what".
- "Sales rose 4% in May, highlighting the strength of the brand." → "Sales rose 4% in May."
- "The index is rebuilt nightly. That is the whole value of the design." → "The index is rebuilt nightly."
- Leave it when it adds a fact or a reason that the reader could check: "The valve closed, cutting pressure to 2 bar." "The lock has a timeout, which is why a crashed job cannot block the next one."

**Balance without an answer.** Every point gets a counterpoint and nothing is decided.
- "There are pros and cons, and the right choice depends on your needs." → Say what it depends on if the text knows. Otherwise cut.
- Leave real uncertainty alone.

## 2. Unsupported or inflated claims

**Inflated importance.** An ordinary event becomes a milestone, a turning point or part of a wider movement.
- "The 2.1 release marks a pivotal moment in the project's journey, adding CSV export." → "Version 2.1 adds CSV export."

**Unnamed authority.** "Experts say", "studies show", "it is widely regarded".
- Name the source if the text gives it. Otherwise drop the "experts say" and look at the claim:
  - A claim about this subject ("a restore takes up to an hour") stays. Tell the author it needs support.
  - A general finding or sweeping claim ("most founders fail at pricing", "teams that rest ship faster") or a truism ("focus matters") goes. Tell the author, who may have the source.

**Sales praise.** Praise that any product or place could claim.
- "Nestled in the vibrant heart of the old town, the hotel boasts breathtaking views." → "The hotel is in the old town and has views." Tell the author that naming the view would help.

**Vouching for the work.** The text praises the care or originality that went into it: "written from scratch", "carefully crafted", "we did all the research ourselves".
- "This guide was lovingly put together by our team. It follows the 2023 fire code." → "This guide follows the 2023 fire code."
- Delete it. If the text says what the work is based on, keep that part.
- Leave facts that help the reader judge the work: who wrote it, how it was tested ("tested on 40 devices"), a disclosure that AI or a sponsor was involved, a declaration that an exam or a journal asks for, or a method that sets a product apart, such as "baked from scratch every morning".

**Hollow superlative.** The subject is called the worst, the biggest or the most dangerous of its kind, and nothing ranks it.
- "The most dangerous failure of all is the silent one: the job exits with 0 and writes no file." → "The job can fail silently: it exits with 0 and writes no file."
- Leave it when the text or a named source does the ranking, when the order tells the reader what to do first ("Check the fuse first, the most common cause"), and when it is plainly the author's opinion.

**Stacked hedges.** Several qualifiers guard one claim.
- "It could potentially be argued that this may slow writes." → "This may slow writes."
- Keep one hedge if the original was unsure. Removing all of them changes the claim.

**Flattery.** Praise for the reader or their question that would fit anyone. "Great question!", "You're absolutely right", "As a forward-thinking leader, you know..."
- "What a fantastic question! The limit is 50 users." → "The limit is 50 users."
- "You're absolutely right to think about this" agrees with nothing. → Delete.
- Praise can carry an answer, so keep that part: "You're absolutely right, the date was wrong" → "You're right, the date was wrong."
- Leave thanks, and praise that names what was good, as the writer put it: "Great catch on the null check. It would have crashed on empty files."

**False candour.** "Honestly", "let's be real", "here's the thing", used to sound frank.
- Delete, unless it is how this author talks.

## 3. Sentences written for effect

**Knocking down a claim nobody made.** "Not X but Y", "it isn't just X, it's Y", "less X, more Y".
- "This isn't just a style guide. It's a way of thinking." → Say what the guide contains.
- Leave it when readers do hold the first view, or the contrast is the information: "The limit is per user, not per team."

**Question and reveal.** The writer asks a question only to answer it, or withholds the point for effect.
- "The result? Faster builds." → "Builds are faster."

**Dramatic fragments.** Short, clipped lines arranged for effect. "No setup. No config. Just code."
- → "It needs no setup or configuration."
- Leave the odd one in personal writing.

**Automatic threes.** Adjectives, nouns or clauses arrive in threes whether or not there are three things.
- "A fast, reliable and intuitive tool" → Keep the ones that the text supports.
- Leave a list of three real items.

**Closing maxim.** A paragraph ends on a line built to be quoted.
- "Because in the end, good data is good business." → Delete.
- If the text gives the fact under the line, use the fact. "A backup you never restore is a wish. Two of our five backups failed to restore in March." → "Two of our five backups failed to restore in March."
- If the line holds an opinion that the text gives nowhere else, keep the opinion and state it plainly.
- Leave the line when it is the explanation. "A queue hides a slow worker. It does not speed one up." gives the reader the reason, and a plain version would only be longer. To test it, cut the line and see whether the reader still knows why.
- When you make a memorable line plain, say so in the note, because the author may prefer to keep it.

**Decorative metaphor.** Tapestries, journeys, landscapes, symphonies and bridges stand in for a plain noun.
- "Navigating the complex landscape of tax rules" → "Working through tax rules"
- Leave a metaphor that explains something, or that the author carries through on purpose.

**Ideas that act like people.** A rule "answers", data "tells a story", a design "invites".
- "Our survey data tells a clear story: 62% of members want evening classes." → "In our survey, 62% of members want evening classes."
- Leave the ordinary uses: the chart shows, the law requires, the test expects, the results suggest.

## 4. Word choice

**Dressed-up verbs.** "Serves as", "functions as", "boasts", "features", "stands as" where "is" or "has" will do.

**Verbs buried in nouns.** "Conduct an analysis of" → "analyse". "Provides support for" → "supports".

**Roundabout phrase.** Several words, or an abstract image, stand in for a direct phrase that means the same.
- "claims that go further than the text supports" → "claims that the text doesn't support"
- "It tells you whether or not it is the case that a file changed." → "It tells you whether a file changed."
- Act when the direct phrase keeps the whole meaning. At light, suggest it in the note and leave the text. In a check, list it as a numbered fix. At medium and heavy, change it.
- Leave wording that is only simple or formal, a set phrase in the author's English, a phrase that carries a condition or a doubt, and the way the author talks.

**Fashionable filler.** Words such as "delve", "robust", "seamless", "leverage", "crucial", "intricate", "testament", "underscore", "foster".
- One is weak evidence. A cluster usually means that the sentence says little, so ask what it says and write that.
- Keep words with a technical meaning: a "robust estimator", financial "leverage".

**Empty intensifiers.** "Genuinely", "truly", "simply", "exactly", "at all", added for force.
- "This is a genuinely useful way to simply see exactly what changed." → "This is a useful way to see what changed."
- Leave a single one. Look for several close together.
- Leave one that carries meaning: "exactly 12 bytes", "it does not retry at all", "simply connected". Leave those that belong to the way the author talks.

**Synonym cycling.** One thing gets three names to avoid repetition: "the service", "the platform", "the solution".
- Pick the clearest and repeat it.

**Empty connectors.** "Moreover", "furthermore", "additionally", "it is worth noting that".
- Delete where the order already shows the link. Use "but", "so" or "because" where the logic needs a word.

## 5. Structure and formatting

**Same shape everywhere.** Each paragraph has a topic sentence, three supports and a wrap-up, or every section is the same length.
- Merge thin sections and let the important one be longer.

**Three-beat arc.** Paragraph after paragraph makes the same three moves: a calm setup, a turn, and a short line to land on.
- "We treated onboarding as paperwork. Then a new hire waited nine days for a laptop. That was the wake-up call.
  We assumed that managers knew the plan. Then we asked five of them, and none did. Silence is not alignment."
  → "We treated onboarding as paperwork, but a new hire waited nine days for a laptop. None of the five managers we asked knew the plan, though we had assumed that they did."
- Judge the run, not one paragraph. To test it, cover the middle of each paragraph and see whether you can still guess its shape. Two in a row are weak evidence, and three or more are a habit.
- At light, delete a landing line that says nothing and leave the rest, then name the pattern in the note. At medium, reword inside each paragraph so that some start with the fact. At heavy, merge the paragraphs that make one point.
- Do not flatten every paragraph into a new shared shape.
- Leave a single paragraph built this way, a story in which the turn is what happened, and an argument in which each turn gives a reason. In those, cutting the turn would lose something.

**Same opening again.** Several paragraphs or bullets in a row start with the same word or frame.
- "By caching results, we save time. By batching writes, we save disk. By pruning logs, we save space." → "Caching results saves time. Batched writes are easier on the disk, and pruned logs take less space."
- Start each one with what is new in it, or merge the ones that make the same move. Do not hide the repeat behind a connector or a synonym.
- Leave numbered steps, reference entries, legal clauses and a refrain that the author chose.

**Bullets for a single thought.** An argument is split into fragments, so the reader has to rebuild the reasoning.
- Turn it back into sentences. Leave steps, options and reference lists.

**Table for plain text.** The cells hold sentences or a single line of reasoning, and nothing is compared from one row to the next.
- A table with the columns "Aspect" and "Description" and three rows of prose → A paragraph, or a list if people will scan it.
- Leave a table that people look things up in or compare across, however small.

**Label and restate.** "**Speed:** Speed is improved by caching."
- → "Caching makes it faster." In a list that people scan, keep the label and make the rest say something new: "**Speed:** Results are cached."

**Heading for every paragraph.** Keep the headings that a reader would search for.

**Vague heading.** The heading does not say what the reader does or gets in the section, or leans on a word like "it" that it never explains.
- "How much it changes", above a choice of three strengths → "Choose the strength of the rewrite"
- At light, suggest a better one in the note. In a check, list it as a numbered fix. At medium and heavy, change it, unless something links to it.
- Leave short headings that readers look for, such as "Install", "Usage" and "Sources", and headings in essays, stories and articles, where the author may want to intrigue.

**Decoration.** Bold on scattered phrases, emoji on headings, Title Case where the rest of the document uses sentence case, arrows in place of words.
- Match the conventions of the document around it.
- Leave em dashes alone, however many there are.

## 6. Chat and draft leftovers

Remove these wherever they appear, except placeholders.

- Chat replies: "Certainly! Here's a revised version", "I hope this helps", "Would you like me to expand on this?"
- Notes on the model's limits: "As of my last update"
- Unfilled placeholders: "[Company Name]", "INSERT SOURCE". Do not fill one in or delete it, because it marks something the author still owes the reader. Point it out in your note.
- Broken citation marks and tracking tags left by a chatbot. Remove the marks and the tag, keep the rest of the link, and tell the user to check the reference, because the source behind it may not exist.
- Notes about the edit in the finished text: "This section has been updated to be clearer".

## 7. What does not count as slop

None of these show that a text is slop or that a model wrote it.

- Correct grammar and spelling, or a formal tone
- Simple vocabulary and short, similar sentences, which are common in second-language writing
- Dashes, semicolons, curly quotes, or "however"
- An uncommon word used correctly
- The passive voice, which some studies find models use less than people do
- An AI detector's score

Contractions and slang do not show that a person wrote it, because models use them too.

## 8. Claims to question

Only the author can say what is true here, so ask in the note and leave the sentence as it is.

Ask only when you can point to the reason: other words in the text, or another file that you have opened. Name the place. Do not say that you compared the text with code or a page that you have not read, and do not use your own general knowledge as if the text had said it.

**Wider than its own detail.** The text says "every", "all", "never" or "any", and then shows an exception or covers only one case.
- "Every action is logged." Further down: "Read requests are not recorded." → "Line 4 says that every action is logged, and line 31 says that read requests are not. Which is right?"
- Leave it when nothing goes against it. Leave instructions ("always wear gloves"), and everyday exaggeration that no reader takes literally ("everyone loved the cake").

**Possible, stated as certain.** The text promises a result that its own words make only likely.
- "If the upload times out, run it again and it will work." The text gives a slow network as the cause. → "Will a second try always work, or only once the network recovers?"
- Leave plain descriptions of what something does: "The command deletes the folder."

**Numbers that disagree.** Two figures are given for the same thing, in one text or across files that you were given together.
- "The introduction says that refunds take 14 days and the table says 30. Which is right?"
- Leave figures that measure different things or different dates, and a rounded figure beside its exact one ("about 500" and "487").
- Do not choose one or cut one, since that hides the question.

## 9. Slop to leave

Rule 8 of the skill protects slop that a text needs. What surrounds a passage shows what it is for: the label above it, the file and folder names, the checks beside it, and what the next sentence says about it.

**References.** Leave the title of a cited work, however it reads. The label or description beside it is the author's, so check it as closely as any other sentence, and make a slogan plain.
- "Our guide delves into the vibrant world of citations: [Delving into LLM-assisted writing](https://arxiv.org/abs/2406.07016)." → "Our guide covers citations: [Delving into LLM-assisted writing](https://arxiv.org/abs/2406.07016)."

**Eval and test sets.** Leave the samples, the saved replies and the phrases that a check looks for. Fix the README, the instructions and the reasons.
- "Clean up this folder" does not cover the samples in it. If the user names a sample as the file to clean, say what it is and ask before you edit it.

**Prompts.** Leave the bad examples, the sample inputs and the phrases that the prompt bans. Fix the instructions.
- Fix slop in a good example as well, since the model will copy it, and say so in the note.

**Texts about slop.** Leave the lines that the author quotes to discuss. Fix the discussion.

These are not samples:
- the author's own slogan in quotation marks, or a pull quote that repeats the article
- a vague claim that starts with "for example"
