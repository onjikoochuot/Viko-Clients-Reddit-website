---
title: 'The early 2027 ad platform deadlines nobody talks about'
description: Eight early 2027 ad platform deadlines on Google, Meta and LinkedIn, checked on official pages, with what happens to your bill, tracking and reach if you do nothing.
date: '2026-12-29'
category: Marketing news
author: Elvis Ochuot
thumbnail: /media/uploads/the-early-2027-ad-platform-deadlines-nobody-talks-about/ad-deadlines-cover.webp
thumbnail_alt: 'Cover graphic: The early 2027 ad platform deadlines nobody talks about'
draft: false
---
<p>Eight changes hit Google, Meta and LinkedIn ad accounts between January 1 and the end of February 2027, and most of them happen whether you log in or not.</p>
<p>That's the whole article, honestly. The rest is the detail: which change does what, when, and the one setting to touch before it does. We checked every date below on the platform's own pages on December 29, 2026. If a platform gives a month and no day, so do we.</p>

<h2>Dear person who runs their own ads</h2>
<p>You're probably not an agency with 30 client accounts and a developer on call. You're the marketer at a 12-person company, or the founder who set up Google Ads in 2023 and checks it on Mondays. Every deadline roundup this month is written for agencies, full of API queries and bulk scripts. Fair enough, they need that. But tbh most of these changes land hardest on the small account nobody is watching.</p>
<p>The pros don't trust their memory on this either. One r/PPC thread on December 26 asked whether people keep a log of changes that happen outside the ad account, because a platform tweak can look exactly like a bad week (<a href="https://www.reddit.com/r/PPC/comments/1yu3phu/do_you_keep_a_change_log_for_things_happening/">r/PPC</a>). Keep this page as that log.</p>
<p>Here's the bit nobody frames clearly. Of the eight changes, <strong>five change something for you</strong> unless you act, and <strong>three switch something off</strong>. Some come with an email. Emails go to whoever set up the account, and ngl, that person may have left.</p>

<h2>What we checked, and what we found</h2>
<p>We started from the two most complete public roundups (<a href="https://toffu.ai/blog/january-2027-ad-platform-deadlines-agencies">Toffu's agency checklist</a> and <a href="https://enlightened-media.com/blog/google-ads-changes-2027/">Enlightened Media's do-nothing guide</a>), then opened the official Google, Meta and LinkedIn page for each change ourselves. We kept the eight we could confirm word for word and dropped the rest. Then we sorted them by what happens if you ignore them.</p>
<table><tbody>
<tr><th><p><strong>When</strong></p></th><th><p><strong>Change</strong></p></th><th><p><strong>If you do nothing</strong></p></th><th><p><strong>Hits your</strong></p></th></tr>
<tr><td><p>Jan 1</p></td><td><p>Google surcharges: France 2% to 3%, Italy 2.5% to 3%, Turkey 4.5% to 2.25%</p></td><td><p>New rate on spend served there, on your next invoice</p></td><td><p>Bill</p></td></tr>
<tr><td><p>January</p></td><td><p>Google tag upgrade for unsupported Tag Manager installs</p></td><td><p>Google upgrades it for you; tag behaviour may change</p></td><td><p>Tracking</p></td></tr>
<tr><td><p>30 days after notice</p></td><td><p>Meta turns on Automatic events for auto-upgraded Pixels</p></td><td><p>New events go live after a 7-day review window</p></td><td><p>Tracking</p></td></tr>
<tr><td><p>Jan 15</p></td><td><p>LinkedIn Marketing API version 202601 sunset</p></td><td><p>Old reporting tools on that version stop working</p></td><td><p>Reporting</p></td></tr>
<tr><td><p>Jan 31</p></td><td><p>Merchant Center: product images at least 500 x 500</p></td><td><p>Products with smaller images can be disapproved</p></td><td><p>Reach</p></td></tr>
<tr><td><p>February</p></td><td><p>Existing call-only ads stop receiving impressions</p></td><td><p>The calls simply stop</p></td><td><p>Reach</p></td></tr>
<tr><td><p>February</p></td><td><p>Dynamic Search Ads auto-upgrade to AI Max</p></td><td><p>All three AI Max features switched on</p></td><td><p>Targeting</p></td></tr>
<tr><td><p>February</p></td><td><p>Display Expansion in Search campaigns moves to channel priorities</p></td><td><p>Old spend split goes away; money can shift channels</p></td><td><p>Budget</p></td></tr>
</tbody></table>
<div class="callout callout--info"><p><strong>Caveat.</strong> This is a desk check of official pages on one day, not a test in live accounts. Google rolls some features out account by account, so a setting we describe may not show in yours yet. Platforms also move dates, as Google already did once with Dynamic Search Ads. Check again in late January.</p></div>
<figure><img src="/media/uploads/the-early-2027-ad-platform-deadlines-nobody-talks-about/ad-deadlines-route.webp" alt="Route map from January 1 to February 2027 with eight stops: Google surcharges, Google tag upgrade, Meta Automatic events, LinkedIn API sunset, Merchant Center images, call-only ads stop, Dynamic Search Ads to AI Max, Display on Search moves to channel priorities"><figcaption>The route from January 1 to February. Orange stops change something for you, grey stops switch something off.</figcaption></figure>

<h2>The money one: Google's surcharges</h2>
<p>Google adds a regulatory fee when your ad is <em>shown</em> in certain countries, and the rule that trips people up is this: it applies "regardless of where your actual business is located" (<a href="https://support.google.com/google-ads/answer/9750227">Google Ads Help</a>). From January 1, France goes from 2% to 3%, Italy from 2.5% to 3%, and Turkey drops from 4.5% to 2.25%.</p>
<p>So a Nairobi safari company running Google Ads to travellers in France pays the French rate. Worked example, assuming $800 a month of spend served in each country:</p>
<ul>
<li><p>France: the fee goes from $16 to $24 a month.</p></li>
<li><p>Italy: from $20 to $24.</p></li>
<li><p>Turkey: from $36 down to $18.</p></li>
</ul>
<p>Small money per country, sure. But if your budget sheet is built on spend including fees, your January numbers won't match December's and you'll waste an afternoon working out why. Check spend by user location now, update the sheet, done.</p>

<h2>The quiet tracking two</h2>
<h3>Your Google tag might get rewired</h3>
<p>Some sites load a GA4 or Google Ads tag (an ID starting with G-, AW- or DC-) through the Tag Manager snippet. Google calls that an unsupported install and says it "may experience unexpected changes to their tag behavior" (<a href="https://support.google.com/tagmanager/answer/17231523">Tag Manager Help</a>). Its release notes say those sites get the upgrade in January 2027 and should fix things first (<a href="https://support.google.com/tagmanager/answer/4620708">release notes</a>). If a freelancer built your site years ago and you've never looked at the tag, this is the one to ask about. After any fix, check that conversions still record.</p>
<h3>Meta may add conversion events you didn't set up</h3>
<p>For Pixels that are auto-upgraded, Meta turns on Automatic events 30 days after it notifies you, unless you opt out first (<a href="https://www.facebook.com/business/help/1292598407460746">Meta Business Help</a>). Each new event gets a 7-day review window, then goes live if you do nothing. The catch, in Meta's own words: a higher event count "does not always mean that more unique conversions happened". Automatic Purchase events also carry no value or currency. IMO, if you already track purchases properly, opt out. If you track almost nothing, leave it on and review each suggestion inside the 7 days.</p>

<h2>The three that switch things off</h2>
<p><strong>LinkedIn, January 15.</strong> Marketing API version 202601 is sunset that day (<a href="https://learn.microsoft.com/en-us/linkedin/marketing/versioning">LinkedIn docs</a>). You don't touch the API? Your reporting tool or spreadsheet add-on might. Ask the vendor which version they send.</p>
<p><strong>Merchant Center, January 31.</strong> Product images must be at least 500 x 500 pixels, up from 100 x 100 for most products and 250 x 250 for clothing (<a href="https://support.google.com/merchants/answer/12159030">Merchant Center Help</a>). Google says it may serve an optimised version of smaller images "when possible". Don't bet your best sellers on that. Fix the image at the source.</p>
<p><strong>Call-only ads, February.</strong> Nobody could create new ones from February 2026, and in February 2027 existing call-only ads stop receiving impressions (<a href="https://support.google.com/google-ads/answer/16598240">Google Ads Help</a>). Google doesn't convert them. Its replacement is a responsive search ad with a call asset. For a plumber, a clinic or a driving school that lives on phone calls, this is the change that can cut leads to zero in a week. Build the new ad in January, run both side by side, and only remove the old one once the new one brings calls.</p>
<div data-youtube-video=""><iframe allowfullscreen="" src="https://www.youtube-nocookie.com/embed/O0PkMXKfCHU?modestbranding=1&amp;rel=1" title="Google Is Ending Call-Only Ads? 3 Steps to Keep Leads Coming"></iframe></div>
<p>Above: a short walkthrough of moving from call-only ads to responsive search ads with call assets.</p>

<h2>The two that hand Google the wheel</h2>
<p><strong>Dynamic Search Ads to AI Max.</strong> Google pushed this back once, saying advertisers needed more time, and the sunset and auto-upgrade now begin in February 2027 (<a href="https://blog.google/products/ads-commerce/dsa-upgrade-to-ai-max-2026/">Google blog</a>). After the upgrade, search term matching, text customisation and final URL expansion are all on, with your old URL rules kept. Google says advertisers using all three see 7% more conversions or conversion value on average at a similar cost per result, compared with search term matching alone. That's Google's number, not ours. Our view: upgrade one campaign yourself in January, read its search terms after a week, and switch off final URL expansion if it sends people to blog posts instead of service pages.</p>
<p><strong>Display inside Search campaigns.</strong> If you ticked the Display Network box when you built a Search campaign, it changes in February. Google's help page says the old split goes away and spend may shift between Search, search partners and Display.</p>
<figure><img src="/media/uploads/the-early-2027-ad-platform-deadlines-nobody-talks-about/display-quote-card.webp" alt="Quote card from Google Ads Help: the current spend allocation setup will go away, with the fix: set the Display Network to Low priority with a 50% daily budget allocation; Target Impression Share campaigns lose Display; set it in each account"><figcaption>One sentence from Google's help page, and the setting that answers it.</figcaption></figure>
<p>Google's own fix to keep things roughly as they are: set the Display Network to Low priority with a 50% daily budget allocation, which it calls best effort (<a href="https://support.google.com/google-ads/answer/18385152">Google Ads Help</a>). If you bid for Target Impression Share, Display stops serving in those campaigns anyway. Two practical notes: you can't set this from a manager account, and Google says support in Google Ads Editor and the API is on the way. So it's a click-by-click job in the interface, account by account.</p>
<div class="link-card" data-url="https://vikoredditexperts.com/insights/how-to-test-chatgpt-ads-in-2027-on-a-small-budget/" data-title="How to test ChatGPT ads in 2027 on a small budget" data-description="A step-by-step test plan for the newest ad channel, with budgets and what to measure."><a href="https://vikoredditexperts.com/insights/how-to-test-chatgpt-ads-in-2027-on-a-small-budget/">How to test ChatGPT ads in 2027 on a small budget</a></div>

<h2>Your 20-minute January list</h2>
<ol>
<li><p>Pull spend by user location for France, Italy and Turkey. Update your budget sheet.</p></li>
<li><p>Open your site's page source or Tag Assistant. If a G- or AW- ID loads through the Tag Manager snippet, fix it.</p></li>
<li><p>Find Meta's Automatic events email. Decide: opt out, or review each event.</p></li>
<li><p>Ask your reporting vendor which LinkedIn API version they use.</p></li>
<li><p>Download Merchant Center's list of images that are too small. Replace them.</p></li>
<li><p>Replace every call-only ad with a responsive search ad plus a call asset.</p></li>
<li><p>Upgrade one Dynamic Search Ads campaign to AI Max on your terms.</p></li>
<li><p>Set Display to Low priority in each Search campaign that uses it.</p></li>
</ol>
<p>If you're also planning new channels, our guides to <a href="https://vikoredditexperts.com/insights/how-to-test-chatgpt-ads-in-2027-on-a-small-budget/">testing ChatGPT ads</a> and to <a href="https://vikoredditexperts.com/insights/fender-and-agents-md-what-brands-should-tell-ai-shopping-agents/">what brands should tell AI shopping agents</a> are the next reads. And if a tracking hiccup ever turns into angry reviews, start with <a href="https://vikoredditexperts.com/insights/online-reputation-management-what-it-is-and-how-it-works/">how online reputation management works</a>.</p>

<h2>What to watch after February</h2>
<ul>
<li><p><strong>Editor and API support for channel priorities.</strong> Google says it's on the way. Once it lands, bulk changes get much easier.</p></li>
<li><p><strong>Late January date checks.</strong> Google moved the Dynamic Search Ads date once already. Recheck the official pages in the last week of January.</p></li>
<li><p><strong>Your February search terms report.</strong> The first full month after the AI Max upgrade is when surprise queries show up. Put a reminder in for the second week of February.</p></li>
<li><p><strong>Other people's checklists.</strong> Practitioners keep posting them, like <a href="https://www.linkedin.com/posts/innovativemarketer_call-only-ads-stop-in-february-2027-activity-7539895017059016704-BbeL">Arjun Nair's call-only reminder on LinkedIn</a>. Compare notes; dates still need checking at the source.</p></li>
</ul>

<h2>Frequently asked questions</h2>
<h3>Do I have to do anything on January 1?</h3>
<p>Only update your budget maths if you serve ads in France, Italy or Turkey.</p>
<h3>Will my call-only ads convert automatically?</h3>
<p>No. You have to build the responsive search ad with a call asset yourself.</p>
<h3>Can I stop Dynamic Search Ads becoming AI Max?</h3>
<p>No, but you can upgrade early and choose which AI Max features stay on.</p>
<h3>Does Meta's Automatic events change my own events?</h3>
<p>It adds new ones next to yours; it can inflate counts, so decide before the 30 days end.</p>

<h2>So, over to you</h2>
<p>Which of these eight would have caught you out if nobody had told you, and who in your company actually reads the platform emails?</p>
