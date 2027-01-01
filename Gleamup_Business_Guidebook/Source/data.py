"""Shared facts and lists. Every official figure was read on 1 January 2027."""
U=dict(
 fees='https://www.nj.gov/treasury/revenue/fees.shtml', reg='https://www.nj.gov/treasury/revenue/gettingregistered.shtml', brc='https://www.nj.gov/treasury/revenue/busregcert.shtml',
 filings='https://business.nj.gov/pages/filings-and-accounting', stguide='https://nj.gov/treasury/taxation/pdf/pubs/sales/su4.pdf', stfile='https://www.nj.gov/treasury/taxation/su_12.shtml',
 tmfee='https://www.uspto.gov/trademarks/trademark-fee-information', tmtime='https://www.uspto.gov/dashboard/trademarks/application-timeline.html', tmkeep='https://www.uspto.gov/trademarks/maintain/keeping-your-registration-alive', tmsearch='https://tmsearch.uspto.gov',
 njmark='https://www.nj.gov/treasury/revenue/regmark.shtml', detail='https://gleamupdetailing.com/about-us/', ai='https://www.copyright.gov/newsnet/2025/1060.html', cpfaq='https://www.copyright.gov/help/faq/faq-protect.html', cpfee='https://www.copyright.gov/newsnet/2026/1100.html', cpsched='https://www.copyright.gov/rulemaking/feestudy2026/',
 wc='https://www.nj.gov/labor/workerscompensation/employer-requirements/index.shtml', abc='https://www.nj.gov/labor/myworkrights/worker-protections/independent_contractors/', wage='https://www.nj.gov/labor/wageandhour/', sick='https://www.nj.gov/labor/myworkrights/leave-benefits/sick-leave/', rates='https://www.nj.gov/labor/ea/employer-services/rate-info/', small='https://newjerseypayrollguide.com/blog/new-jersey-minimum-wage-2027',
 payt='https://www.nj.gov/labor/myworkrights/wages/pay-transparency', retain='https://pub.njleg.gov/Bills/2022/PL23/128_.HTM', sbs='https://www.nj.gov/labor/wageandhour/tools-resources/laws/statebuildingservicecontractsact.shtml', liab='https://pub.njleg.gov/Bills/2022/AL22/92_.HTM',
 cert='https://nj.gov/treasury/revenue/business-cert-program.shtml', njstart='https://www.njstart.gov', canspam='https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business', gbp='https://support.google.com/business/answer/9157481',
 sbdc='https://njsbdc.com', wcec='https://www.wcecnj.org', boma='https://bomanewjersey.wildapricot.org', ifma='https://ifma.org/membership/networks/local-chapter-map/chapter-details/new-jersey', cwc='https://gocitywide.com/contractors/', cwl='https://gocitywide.com/locations/',
 issa='https://www.issa.com/articles/commercial-cleaning-rates-per-square-foot/', issat='https://www.issa.com/articles/how-to-calculate-cleaning-times/', heits='https://www.dol.gov/newsroom/releases/whd/whd20160510', boi='https://www.fincen.gov/boi', wagejan='https://americabynumbers.com/salary/janitors-and-cleaners-except-maids-and-housekeeping-cleaners-salary-in-new-jersey/',
 brok='https://njbiz.com/jll-nj-commercial-real-estate-rankings-2026/', dev='https://njbiz.com/prologis-leads-njbiz-2026-commercial-real-estate-developers/', ein='https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number', osha='https://www.osha.gov/hazcom', sam='https://sam.gov')
# name, type, where, phone, link, why / what to ask, group
PROSPECTS=[
 ('Gervin Management','Property manager','Parsippany','973-335-5587','https://www.gervinmanagement.com/contact-us/','Says it manages office, retail, industrial and strip centers in NJ.','1 Local property managers'),
 ('Comet Management','Property manager','Hamburg','973-823-8240','https://www.cometmanagement.com/contact','Says it manages office, retail and mixed-use in north and central NJ, and selects vendors for owners.','1 Local property managers'),
 ('Vantage Property Managers','Property manager','Cherry Hill','856-454-3004','https://www.vantagepm.com/commercial-property-management/vendor-coordination/','Says it manages office, medical office, retail and industrial across NJ. Has a vendor coordination page.','1 Local property managers'),
 ('The Alexander Group','Property manager','Jersey City (mail)','201-420-1300','https://alexandergroupnj.com/contact/','Says it manages office, industrial, retail and multifamily in northern NJ.','1 Local property managers'),
 ('Avallon Real Estate Group','Property manager','Princeton','609-436-5221','https://avallonre.com/contact-avallon-real-estate-group/','Says it manages office, retail and mixed-use in NJ and PA.','1 Local property managers'),
 ('Bergman Real Estate Group','Office owner and manager','Several NJ cities','','https://www.bergmanrealty.com/contact-us/','Lists office space in many NJ towns, including Edison, Iselin, Paramus and Parsippany.','1 Local property managers'),
 ('Onyx Equities','Owner and manager','Woodbridge','732-362-8800','https://www.onyxequities.com/','Says it offers property management for commercial properties, in NJ and other states.','2 Owners and larger firms'),
 ('Denholtz','Owner and operator','Red Bank','732-388-3000','https://www.denholtz.com/contact','Runs its own industrial, flex and office buildings in-house. Ask who buys cleaning.','2 Owners and larger firms'),
 ('Hampshire Real Estate Companies','Owner and manager','Morristown','973-292-9595','https://www.hampshireco.com/contact','Industrial, grocery, self-storage and multifamily.','2 Owners and larger firms'),
 ('Edison Properties','Owner','Newark','','https://www.edisonproperties.com/contact/','Says daily operations are run by partners and outside managers. Ask who manages each building.','2 Owners and larger firms'),
 ('JLL, Cushman & Wakefield, CBRE, Newmark, Lee & Associates','Large real estate firms','NJ offices','','https://njbiz.com/jll-nj-commercial-real-estate-rankings-2026/','Top five on the NJBIZ 2026 brokerage list. Ask the NJ office who manages buildings and how vendors register.','2 Owners and larger firms'),
 ('Prologis, Matrix Development, Greek Real Estate Partners, Lincoln Property','Large owners and developers','NJ offices','','https://njbiz.com/prologis-leads-njbiz-2026-commercial-real-estate-developers/','On the NJBIZ 2026 developer list. Mostly big buildings: read the worker retention rule first.','2 Owners and larger firms'),
 ('City Wide, Central New Jersey','Hires cleaning contractors','East Brunswick','732-377-3737','https://gocitywide.com/contractors/','Asks for an established business with liability and workers\u2019 compensation insurance and your own equipment.','3 Subcontract work'),
 ('City Wide, Metropolitan New Jersey','Hires cleaning contractors','Cedar Knolls','','https://gocitywide.com/contractors/','Same application form.','3 Subcontract work'),
 ('City Wide, Northern New Jersey','Hires cleaning contractors','Westwood','','https://gocitywide.com/contractors/','Same application form.','3 Subcontract work'),
 ('City Wide, Liberty Harbor','Hires cleaning contractors','Kearny','','https://gocitywide.com/contractors/','Same application form.','3 Subcontract work'),
 ('City Wide, Southern New Jersey','Hires cleaning contractors','Cherry Hill','','https://gocitywide.com/contractors/','Same application form.','3 Subcontract work'),
 ('BOMA New Jersey','Association of building owners and managers','Statewide','973-696-2914','https://bomanewjersey.wildapricot.org','Has allied service partners and monthly meetings. Ask for the allied dues and whether you can visit first.','4 Where buyers meet'),
 ('IFMA New Jersey','Association of facility managers','Statewide','','https://ifma.org/membership/networks/local-chapter-map/chapter-details/new-jersey','Members run buildings for the companies inside them. Ask for associate membership.','4 Where buyers meet'),
]
PLAN=[
 (1,'Search the name everywhere: USPTO, NJ business names, Google, domains, social handles','Name'),(1,'Book a trademark attorney for a clearance opinion on Gleamup','Name'),(1,'Book a free NJSBDC advisor','Help'),
 (2,'Decide: keep the name or use the backup. Stop here until this is settled','Name'),(2,'Write your service list, service area and smallest job','Offer'),(2,'Get three insurance quotes, including workers\u2019 compensation','Insurance'),
 (3,'Form the LLC online ($100)','Legal'),(3,'Get the free EIN at irs.gov','Legal'),(3,'File NJ-REG, at least 15 business days before you start work','Tax'),(3,'Open the business bank account and a second account for sales tax','Money'),
 (4,'Meet an accountant: LLC tax choice, sales tax, payroll, bookkeeping','Money'),(4,'Buy the domain; set up business email and a business phone number','Marketing'),(4,'File the trademark application, if the attorney agrees','Name'),
 (5,'Insurance starts. Ask for a sample certificate of insurance','Insurance'),(5,'Buy one starter kit. Time yourself cleaning a real space','Operations'),(5,'Have a lawyer review the service agreement','Legal'),
 (6,'Website live. Google Business Profile submitted. LinkedIn page and your own profile ready','Marketing'),(6,'Build a list of 100 companies in the prospect tracker','Sales'),
 (7,'Start outreach: 10 calls, 10 emails and 5 visits a week','Sales'),(7,'Start the social calendar: three posts a week','Marketing'),(7,'Apply to City Wide as a contractor if you want subcontract work','Sales'),
 (8,'Follow up everyone from week 7. Aim for two walkthroughs','Sales'),(8,'Write the job ad and the cleaner interview questions','Hiring'),
 (9,'Send proposals within two working days of each walkthrough','Sales'),(9,'Visit a BOMA NJ or IFMA NJ event','Sales'),
 (10,'Hire the first cleaner as an employee; set up payroll','Hiring'),(10,'Safety and chemical training, recorded and signed','Operations'),
 (11,'First site starts. Be there every night of week one','Operations'),(11,'Inspect with the form and send the client the result','Operations'),
 (12,'Ask the first client for a review and one introduction','Marketing'),(12,'Apply for WBE and SBE certification (fee waived)','Growth'),(13,'Review the numbers: hours planned against hours worked, cash, pipeline','Money')]
DEAD=[('15 business days before starting work','File NJ-REG with the State',U['stguide']),('April 20, July 20, October 20, January 20','Quarterly sales tax return (ST-50) and payment, even if the client has not paid you yet',U['stfile']),
 ('The 20th of the next month','Monthly sales tax payment, only if last year\u2019s sales tax was over $30,000 and this month\u2019s is over $500',U['stfile']),('Last day of the month you formed the LLC, every year','Annual report, $75. Miss two years in a row and the State can revoke the company',U['filings']),
 ('April 15, June 15, September 15, January 15','Federal and NJ estimated income tax. Ask your accountant for the amounts',''),('Every quarter','Payroll tax returns. Let the payroll service file them',''),('By January 31','W-2 forms to employees; 1099 forms to contractors',''),
 ('Within 20 days of hiring','Report the new employee to the State. Your payroll service can do this',''),('Every July 1','New Jersey employer payroll rates can change',U['rates']),('Every January 1','New Jersey minimum wage changes',U['wage']),('Every year','Insurance renewals: send new certificates to every client',''),('Years 5 to 6 and 9 to 10 after trademark registration','File to keep the trademark alive',U['tmkeep'])]
W=['Meet','Show','Teach'] 
SOCIAL=[ # (week, pillar, where, picture, caption)
 (1,'Meet','LinkedIn','You, in work clothes, looking at the camera','I\u2019m [first name]. I started Gleamup because [your real reason]. We clean offices in [counties], after your team goes home. If your office could be better looked after, I\u2019d like to see it.'),
 (1,'Teach','Instagram','Your hand wiping a light switch','Five things people touch in an office that rarely get cleaned: light switches, door plates, fridge handles, the copier panel, chair arms. Check yours today.'),
 (1,'Show','Instagram','Your kit laid out in order on a clean floor','What we bring on the first night. Separate cloths for the restroom, the kitchen and the desks, so nothing crosses over.'),
 (2,'Teach','LinkedIn','A clipboard on an office table','Comparing cleaning quotes? Ask each company for three things: hours per visit, a certificate of insurance, and who checks the work.'),
 (2,'Show','Instagram','Time-lapse: one kitchen, start to finish','One office kitchen, [minutes] minutes. Sped up, nothing skipped.'),
 (2,'Meet','Facebook','A street or building you know in your area','We\u2019re local. Our first service area is [towns]. If you manage a building here, say hello.'),
 (3,'Teach','LinkedIn','A disinfectant label, close up','Disinfectant needs time. The label says how long the surface must stay wet. Wipe it dry too soon and it has not done its job.'),
 (3,'Show','Instagram','Real before and after of a floor, same angle and light','Same floor, same light, one hour apart.'),
 (3,'Meet','Instagram','Your notebook from a walkthrough','What I write down on a first visit: rooms, floors, sinks, trash, alarm, and the one thing that annoys you most.'),
 (4,'Teach','LinkedIn','An empty meeting room in the evening','Not every room needs cleaning every night. Restrooms and kitchens do. Meeting rooms often don\u2019t. A good plan follows how the office is used.'),
 (4,'Show','Instagram','Color-coded cloths, folded','One color for restrooms, another for kitchens, another for desks. Simple, and easy to check.'),
 (4,'Meet','LinkedIn','You at your desk or in the van','One month in. What I\u2019ve learned: [one honest lesson].'),
 (5,'Teach','Instagram','A keyboard and a phone','Before we clean your desk: put papers away and lock your screen. We clean around things, and we never move documents.'),
 (5,'Show','LinkedIn','The inspection form, filled in, no client name','This is the form we use to check a site. Every room gets a pass or a fix. The client gets a copy.'),
 (5,'Meet','Facebook','Team photo, with permission','Meet [name], who looks after [type of site]. Ask them about [something they chose to share].'),
 (6,'Teach','LinkedIn','A building lobby floor in wet weather','Most of the dirt on your floor walks in through the door. A long mat is the cheapest cleaning you can buy.'),
 (6,'Show','Instagram','A restroom reset, 20 seconds','Restroom reset: trash, sinks, mirrors, toilets, floor, in that order. Always out through the door.'),
 (6,'Meet','LinkedIn','You outside a building with the client, with permission','Thank you to [client, with permission] for trusting us with [site].'),
 (7,'Teach','LinkedIn','Calendar page','Moving office? Book the clean for the empty day between the movers leaving and your team arriving.'),
 (7,'Show','Instagram','Close-up of a vacuum filter being changed','A full vacuum filter pushes dust back into the room. We check ours every [interval].'),
 (7,'Meet','Instagram','Packing the car at dusk','Your evening is our morning.'),
 (8,'Teach','LinkedIn','A simple list on paper','Changing cleaning company without the mess: check the notice period, collect keys and codes, agree the start date, walk the site together.'),
 (8,'Show','Instagram','Glass door before and after','Fingerprints on a glass door are the first thing a visitor sees.'),
 (8,'Meet','Facebook','A training moment, with permission','Everyone on our team is trained on every product before they use it.'),
 (9,'Teach','LinkedIn','A desk with no clutter','How often should an office be cleaned? Start with how many people are in, and on which days. Then look at restrooms.'),
 (9,'Show','Instagram','Time-lapse of a meeting room','Meeting room, ready for 9 am.'),
 (9,'Meet','LinkedIn','Screenshot of a real review, with permission','[Quote a real review, word for word, with the person\u2019s permission.]'),
 (10,'Teach','Instagram','Microfiber cloth in close-up','Use the cloth folded in four. That gives eight clean sides before you need a new one.'),
 (10,'Show','LinkedIn','A building, seen from the street in the evening','What happens in your office between 6 and 9 pm. [List your real steps.]'),
 (10,'Meet','Instagram','You answering the phone','When you call, you get [name].'),
 (11,'Teach','LinkedIn','Certificate of insurance with private details covered','What is a certificate of insurance, and why should you ask every contractor for one? [Two plain sentences.]'),
 (11,'Show','Instagram','Supply closet before and after','A tidy supply closet saves minutes every night.'),
 (11,'Meet','Facebook','Team member receiving thanks, with permission','Thank you, [name], for [what they did].'),
 (12,'Teach','LinkedIn','A phone showing a message','If something is missed, tell us the same day. We\u2019ll tell you when it will be fixed.'),
 (12,'Show','Instagram','Best three photos of the last 12 weeks','Three months of evenings.'),
 (12,'Meet','LinkedIn','You at work','Three months in: [number] sites, [number] people on the team. Thank you. We have room for [number] more offices in [area].')]
# worked example, also the default values in the workbook
EX=dict(sqft=8000,rate=3000,fix=12,fixmin=3,setup=.25,days=5,wage=20.0,fica=.0765,nj=.033,futa=.006,wc=.06,sick=1/30,supplies=110,inspect=3,inspw=30.0,travel=40,over=.12,profit=.12,st=.06625)
def bid(**k):
    e={**EX,**k}; r={}; r['hv']=e['sqft']/e['rate']+e['fix']*e['fixmin']/60+e['setup']; r['visits']=e['days']*52/12; r['hm']=r['hv']*r['visits']
    r['burden']=e['fica']+e['nj']+e['futa']+e['wc']+e['sick']; r['wages']=r['hm']*e['wage']; r['taxes']=r['wages']*r['burden']; r['insp']=e['inspect']*e['inspw']*(1+r['burden'])
    r['direct']=r['wages']+r['taxes']+r['insp']+e['supplies']+e['travel']; r['price']=r['direct']/(1-e['over']-e['profit']); r['over']=r['price']*e['over']; r['profit']=r['price']*e['profit']
    r['hr']=r['price']/r['hm']; r['sf']=r['price']/e['sqft']; r['tax']=r['price']*e['st']; r['total']=r['price']+r['tax']; return r
if __name__=='__main__': print({k:round(v,3) for k,v in bid().items()},len(SOCIAL),len(PLAN))
