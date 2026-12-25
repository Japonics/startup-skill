Status: draft. Not reviewed by a lawyer. Do not publish, sign or file before review.

# Texts: consent, emails, privacy section

Templates to adapt. Write the final texts in the language of the market, from scratch, and have a lawyer read the consent texts and the privacy section once: the legal part of the cookbook article behind this skill has not been reviewed by a lawyer yet. Every company and person in the examples is made up.

## 1. Consent texts

Each text has a version. Store the version with every sign-up and keep each version's exact wording in the workspace (`consent-versions.md`). A changed word is a new version.

Rules the texts follow, and why:

- They say who will write and what will arrive. Consent must be specific and informed (GDPR Art. 4(11)); the person has to know the controller and the purpose (EDPB Guidelines 05/2020, para 64).
- One purpose per box. Launch news and a newsletter are different purposes and need separate consent (GDPR recital 43).
- No pre-ticked box (GDPR recital 32).
- Not bundled with terms or anything else (GDPR Art. 7(2)).
- They mention how to leave (GDPR Art. 7(3)).

**Waitlist consent, version `[date].v1`**

> I want [Company] to email me when [Product] opens, and once to ask how I handle this today.

Variants, when true:

> I want [Company] to email me about the launch of [Product] and to invite me to a 15-minute call.

> I want [Company] to email me when [Product] opens and to send me the early-access price.

Do not write "updates", "news" or "offers" here. Those words describe a newsletter.

**Newsletter consent, separate and optional, version `[date].v1`**

> I also want the [Company] newsletter: about one email a month on [topic]. Optional.

**Line under the form**

> We send one email with a link to confirm. Without your confirmation we send nothing else and delete your details after 7 days. Your data is handled by [full company name]; you can leave at any time with the link in every email. Details: privacy policy.

**When the product does not exist yet (demand test, fake door)**

The test is fine; hiding it is not. The sentence stands above the form, in normal size, before the address is entered:

> [Product] is not available yet. We are finding out whether it is worth building. Leave your address and we will tell you what we decide, whether or not we build it.

After a click on a button for something that is not there:

> You cannot buy this yet, and nothing has been charged. We wanted to know whether anyone needs it. If you do, leave your address and tell us what for.

Do not invent a launch date, users, reviews, a shortage of places or a screenshot of a working product. If the decision is no, write the promised email and delete the list.

## 2. Emails

Plain text first. A text email from a person is read; a designed one looks like marketing. All emails come from an address that receives replies.

### 2.1 Confirmation (sent once, to an unconfirmed address)

It contains nothing but the request to confirm: no product pitch, no logo banner, no discount. It goes to an address whose owner may never have signed up, so it must not be advertising: at that moment nobody has proven consent yet. Keep it bare in every country.

```text
Subject: Confirm your sign-up for [Product]

Hello,

someone entered this address on the waitlist for [Product] at [site].
If that was you, please confirm:

[confirm link]

The link works for 7 days. If you do not confirm, we send nothing else
and delete the address.

Not you? Ignore this email, or remove the address now:
[unsubscribe link]

[Name], [full company name]
[address, register number]
```

### 2.2 Welcome (sent after confirmation)

```text
Subject: You are on the list for [Product]

Hello,

thank you for confirming. This is [first name], one of the two people
building [Product].

What happens next: I will write to you once [Product] opens, which we
expect in [month]. Before that I may write once to ask how you handle
[problem] today.

If you have two minutes now, reply to this email with one sentence:
what is the most annoying part of [problem]?

To leave the list: [unsubscribe link]

[Name], [full company name]
[address, register number]
```

### 2.3 Personal follow-up (written by hand, within a few days)

From the cookbook. Quote a part of their own answer.

```text
Subject: Your sign-up for [Product]

Hi, this is [name]. Thank you for signing up and for your answer about
[part of the answer].

I am building it now and want to understand what this looks like for
you. Do you have 15 minutes this week? I am not selling anything, only
asking how you do it today.

Would Tuesday at 10:00 or Thursday at 16:00 work? If you prefer to
write back, one sentence is enough: what is the most annoying part?

To leave the list: [unsubscribe link]
```

### 2.4 Launch

```text
Subject: [Product] is open

Hello,

you asked me to tell you when [Product] opens. It is open today:

[link]

[One sentence on what it does now, and one on what it does not do yet.]

This is the last email from the waitlist. [If they also chose the
newsletter: You will keep getting the newsletter about once a month.]

To leave: [unsubscribe link]

[Name], [full company name]
[address, register number]
```

After the launch email the waitlist purpose is finished. Delete the entries that have no newsletter consent, or do it at the retention limit, whichever comes first.

### 2.5 Headers for every email after confirmation

```text
From: [Name] <[name]@[domain]>           an address that receives replies
List-Unsubscribe: <https://[domain]/waitlist/unsubscribe?t=[token]>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

A mailing tool adds the last two itself. The sender's identity and a working way to stop are required in every marketing email (Directive 2002/58/EC, Art. 13(4)).

## 3. What goes into the privacy policy

The `privacy-policy` skill writes the policy. Hand it this filled-in section. The anonymous case `case-waitlist-and-landing-page.md` in that skill's references shows the same situation row by row, with what good and weak policies say about it.

```text
Waitlist

Who: [full company name, address], contact [privacy@domain].

What we collect: your email address; your answer to our question, if you
give one; the time and IP address of your sign-up and of your
confirmation; the version of the consent text you saw; where you came
from (campaign parameters in the page address, the site that linked to
us, the page you signed up on). We set no cookie for this.

Why and on what basis:
- to send you the confirmation email, and after you confirm, news of the
  launch and one request for a conversation: your consent (GDPR Art.
  6(1)(a)) and [the national rule on marketing email];
- to keep proof that you consented: our duty to be able to show it (GDPR
  Art. 7(1) and Art. 5(2)); after you leave, our legitimate interest in
  defending against claims (Art. 6(1)(f));
- to see which channels bring sign-ups: our legitimate interest (Art.
  6(1)(f)). [Have a lawyer confirm this basis for your case.]

How it works: sign-up takes two steps. You get one email with a link;
only when you press the button on the page it opens are you on the
list. If you do not confirm, we send nothing else and delete your
details after [7] days.

How long: until [Product] opens, at most [12] months from sign-up, or
until you leave. Proof of consent: [3] years after you leave or the list
ends. [Set these periods with a lawyer.]

Newsletter: a separate, optional consent. You can withdraw it without
leaving the waitlist, and the other way round.

Who receives the data: [mail provider, country], [hosting provider,
country], as our processors. [Transfers outside the EEA and their basis.]

Your rights: to withdraw consent at any time with the link in every
email or by writing to us, without affecting what was done before; to
access, correct, delete, restrict and receive your data; to object to
processing based on our legitimate interest; to complain to [the data
protection authority of the country]. Giving your data is voluntary;
without an email address and your consent we cannot put you on the list.
```
