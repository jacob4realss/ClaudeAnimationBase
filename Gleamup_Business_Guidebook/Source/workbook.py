import sys; from data import *; from openpyxl import Workbook; from openpyxl.styles import *; from openpyxl.utils import get_column_letter as CL; from openpyxl.worksheet.datavalidation import DataValidation; from openpyxl.formatting.rule import FormulaRule
from datetime import date
NV,PB,YL='0B2B52','E8F0F8','FFF4CC'; wb=Workbook(); wb.remove(wb.active); fn=lambda **k:Font(name='Arial',size=k.pop('size',10),**k); ln=Border(bottom=Side(style='thin',color='C5D2DF'))
def sh(t,title,note,w):
    s=wb.create_sheet(t); s.sheet_view.showGridLines=False
    for i,x in enumerate(w): s.column_dimensions[CL(i+1)].width=x
    s['A1']=title; s['A1'].font=fn(size=18,bold=True,color=NV); s['A2']=note; s['A2'].font=fn(color='51657C'); s['A2'].alignment=Alignment(wrap_text=True,vertical='top'); s.merge_cells(start_row=2,start_column=1,end_row=2,end_column=len(w)); s.row_dimensions[1].height=28; s.row_dimensions[2].height=max(18,14*(1+int(len(note)/(sum(w)*.95))))
    s.page_setup.orientation='landscape' if sum(w)>95 else 'portrait'; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0; s.sheet_properties.pageSetUpPr.fitToPage=True; return s
def hd(s,r,c):
    for i,x in enumerate(c): q=s.cell(r,i+1,x); q.font=fn(bold=True,color='FFFFFF'); q.fill=PatternFill('solid',fgColor=NV); q.alignment=Alignment(vertical='center',wrap_text=True)
    s.row_dimensions[r].height=24
def put(s,r,vals,fmt=None,inp=(),bold=False):
    for i,x in enumerate(vals):
        q=s.cell(r,i+1,x); q.font=fn(bold=bold); q.border=ln; q.alignment=Alignment(wrap_text=True,vertical='top',indent=1 if isinstance(x,str) and (not x.startswith('=') or x.startswith('=IF')) else 0)
        if i in inp: q.fill=PatternFill('solid',fgColor=YL)
        if fmt and i in fmt: q.number_format=fmt[i]
M='$#,##0;[Red]-$#,##0'; M2='$#,##0.00'; PC='0.0%'
# --- bid
s=sh('Bid calculator','Bid calculator','Change the yellow cells. Everything else works itself out. Prices come from hours, not from a rate per square foot. The starting numbers are the example in chapter 9.',[46,16,62])
hd(s,4,['The site','','Notes'])
I=[('Client or building','Example office',None,''),('Cleanable area, square feet',EX['sqft'],'#,##0','Floor you actually clean'),('Toilets, urinals and sinks',EX['fix'],'0','Count them on the walkthrough'),('Visits a week',EX['days'],'0.0','')]
r=5
for a,v,f,n in I: put(s,r,[a,v,n],{1:f} if f else None,(1,)); r+=1
hd(s,10,['Your speed','','']); 
for k,(a,v,f,n) in enumerate([('Square feet cleaned in one hour',EX['rate'],'#,##0','Planning assumption. Time yourself and replace it'),('Minutes for each fixture',EX['fixmin'],'0.0','Used as an example by ISSA'),('Set-up and locking, hours a visit',EX['setup'],'0.00','Planning assumption')]): put(s,11+k,[a,v,n],{1:f},(1,))
hd(s,15,['Your costs','',''])
for k,(a,v,f,n) in enumerate([('Cleaner pay, an hour',EX['wage'],M2,'NJ minimum wage from January 1, 2027: $16.48'),('Social Security and Medicare',EX['fica'],'0.00%','Employer share'),('New Jersey employer rates',EX['nj'],'0.00%','New employer, to June 30, 2027. On the first $46,400 of each person\u2019s pay'),('Federal unemployment tax',EX['futa'],'0.00%','Only on the first $7,000 of each person\u2019s pay, so this is a little high'),('Workers\u2019 compensation',EX['wc'],'0.00%','PLACEHOLDER. Use the rate in your insurance quote'),('Sick leave',EX['sick'],'0.00%','One hour for every 30 worked'),('Your inspection hours a month',EX['inspect'],'0.0',''),('Inspection pay, an hour',EX['inspw'],M2,'Pay yourself, even when it is you'),('Supplies a month',EX['supplies'],M,'Products, cloths, pads. Paper and soap only if you provide them'),('Travel a month',EX['travel'],M,''),('Overhead, share of price',EX['over'],PC,'Insurance, phone, software, marketing, office time'),('Profit, share of price',EX['profit'],PC,'Your target'),('Sales tax',EX['st'],'0.000%','New Jersey')]): put(s,16+k,[a,v,n],{1:f},(1,))
hd(s,30,['The answer','A month',''])
A=[('Hours for one visit','=B6/B11+B7*B12/60+B13','0.00',''),('Hours a month','=B31*B8*52/12','0.0','Visits a week \u00d7 52 \u00f7 12'),('Wages','=B32*B16',M,''),('Payroll costs','=B33*SUM(B17:B21)',M,''),('Inspections','=B22*B23*(1+SUM(B17:B21))',M,''),('Supplies and travel','=B24+B25',M,''),('Job cost','=SUM(B33:B36)',M,'What the site costs you'),('Overhead','=B40*B26',M,''),('Profit','=B40*B27',M,''),('YOUR PRICE','=B37/(1-B26-B27)',M,'Before sales tax'),('Sales tax','=B40*B28',M2,'Hold this in the second bank account'),('THE CLIENT PAYS','=B40+B41',M2,'')]
for k,(a,v,f,n) in enumerate(A): put(s,31+k,[a,v,n],{1:f},(),a.isupper())
for rr in (40,42):
    for c in 'ABC': s[f'{c}{rr}'].fill=PatternFill('solid',fgColor=PB)
hd(s,44,['Check it','',''])
for k,(a,v,f,n) in enumerate([('Price for each cleaning hour','=B40/B32',M2,'=IF(B45<30,"Under $30 an hour: probably too low",IF(B45>60,"Over $60 an hour: check your speed and costs","Inside the $30 to $60 range that price guides often quote"))'),('Price per square foot, a month','=B40/B6','$0.000','For comparison only'),('Profit if the work takes 20% longer','=B39-0.2*(B33+B34)',M,'=IF(B47<0,"You would lose money. Raise the price or cut tasks","Still positive")'),('One-time deep clean: hours','=2*B31','0.0','Planning assumption: twice a normal visit. Change it after you see the place'),('One-time deep clean: price','=B48*B45',M,'Before sales tax')]): put(s,45+k,[a,v,n],{1:f})
# --- budget
s=sh('Start-up budget','Start-up budget','Put your real quotes in the yellow cells. Low and high are starting points: the last column says which are official fees and which are estimates.',[48,13,13,15,44]); hd(s,4,['Item','Low','High','Your quote','Basis'])
B=[('Form the LLC',100,100,'Official fee'),('Alternate name, if the trading name is different',0,50,'Official fee'),('Trademark search and opinion by an attorney',500,1500,'Estimate'),('Federal trademark, one class',350,350,'Official fee. Only if the attorney clears the name'),('Lawyer: agreement and contract review',300,1200,'Estimate'),('Accountant: first meeting and set-up',200,800,'Estimate'),('Insurance: first payments and bond',500,2500,'Estimate'),('Vacuum and filters',300,600,'Estimate'),('Mops, buckets, cart, tools',300,600,'Estimate'),('Cloths and products',200,400,'Estimate'),('Safety: gloves, glasses, signs, first aid, labels',200,400,'Estimate'),('Website, domain, email, phone for three months',100,350,'Estimate'),('Cards, one-page sheet, magnetic sign',150,550,'Estimate'),('Uniforms and badges, two people',100,300,'Estimate'),('Payroll and bookkeeping software, three months',150,350,'Estimate'),('Association or chamber membership',0,600,'Estimate. Ask for current prices')]
for k,(a,l,h,n) in enumerate(B): put(s,5+k,[a,l,h,None,n],{1:M,2:M,3:M},(3,))
e=4+len(B); put(s,e+1,['Total before the reserve',f'=SUM(B5:B{e})',f'=SUM(C5:C{e})',f'=SUM(D5:D{e})',''],{1:M,2:M,3:M},(),True)
put(s,e+2,['Reserve: two to three months of job costs',"=2*'Bid calculator'!B37","=3*'Bid calculator'!B37",None,'From the bid calculator'],{1:M,2:M,3:M},(3,)); put(s,e+3,['TOTAL TO HAVE READY',f'=B{e+1}+B{e+2}',f'=C{e+1}+C{e+2}',f'=D{e+1}+D{e+2}',''],{1:M,2:M,3:M},(),True); s.freeze_panes='A5'
# --- cash
s=sh('Cash plan','12-month cash plan','Yellow cells are yours. Clients pay one month after the work. Sales tax is left out because it is never your money. If the last line turns red, you need more reserve, faster payment or slower growth.',[40]+[11]*12)
put(s,4,['Money in the bank at the start',12000],{1:M},(1,)); put(s,5,['Job costs, share of price',"=ROUND('Bid calculator'!B37/'Bid calculator'!B40,2)"],{1:'0%'},(1,)); put(s,6,['Fixed costs a month',450],{1:M},(1,)); put(s,7,['What you pay yourself a month, from month 4',0],{1:M},(1,))
hd(s,9,['']+[f'Month {i}' for i in range(1,13)]); cols=[CL(i) for i in range(2,14)]
put(s,10,['New monthly contracts starting']+[0,0,2750,0,1500,0,2000,0,0,2750,0,0],{i:M for i in range(1,13)},range(1,13))
put(s,11,['Work invoiced']+[f'=SUM($B10:{c}10)' for c in cols],{i:M for i in range(1,13)}); put(s,12,['Money received']+[0]+[f'={c}11' for c in cols[:-1]],{i:M for i in range(1,13)})
put(s,13,['Job costs paid']+[f'=-{c}11*$B$5' for c in cols],{i:M for i in range(1,13)}); put(s,14,['Fixed costs']+['=-$B$6']*12,{i:M for i in range(1,13)}); put(s,15,['Your pay']+[0,0,0]+['=-$B$7']*9,{i:M for i in range(1,13)}); put(s,16,['One-time start-up spending']+[-2500,-1000,-1500]+[0]*9,{i:M for i in range(1,13)},range(1,13))
put(s,17,['MONEY AT THE END OF THE MONTH']+[f'={"$B$4" if c=="B" else cols[i-1]+"17"}+SUM({c}12:{c}16)' for i,c in enumerate(cols)],{i:M for i in range(1,13)},(),True)
s.conditional_formatting.add('B17:M17',FormulaRule(formula=['B17<0'],fill=PatternFill('solid',bgColor='F6C9C4'))); put(s,19,['Lowest point in the year','=MIN(B17:M17)'],{1:M},(),True); s['A21']='The contracts shown are an example to show how the sheet works. They are not a forecast.'; s['A21'].font=fn(italic=True,color='51657C'); s.freeze_panes='B10'
# --- prospects
s=sh('Prospects','Prospect tracker','The first rows are leads found in January 2027. None has been contacted. Add yours below until you have 100. Put a date in "Next step on": it turns yellow when it is due.',[36,25,20,15,40,46,20,15,13,13,30])
hd(s,4,['Company','Type','Where','Phone','Website','Why, or what to ask','Person who decides','Status','Last contact','Next step on','Notes'])
for k,(n,t,w_,p_,u,y,g) in enumerate(PROSPECTS):
    put(s,5+k,[n,t,w_,p_,u,y,None,'New',None,None,None]); s.cell(5+k,5).hyperlink=u; s.cell(5+k,5).font=fn(color='0B4A8F',underline='single')
for q in range(5+len(PROSPECTS),125): put(s,q,[None]*11)
for q in range(5,125):
    for c in(9,10): s.cell(q,c).number_format='mmm d, yyyy'
v=DataValidation(type='list',formula1='"New,Called,Emailed,Visited,Walkthrough booked,Proposal sent,Won,Lost,Not now"',allow_blank=True); s.add_data_validation(v); v.add('H5:H124'); s.conditional_formatting.add('J5:J124',FormulaRule(formula=['AND(J5<>"",J5<=TODAY())'],fill=PatternFill('solid',bgColor='FFE28A'))); s.freeze_panes='B5'; s.auto_filter.ref='A4:K124'
# --- plan
s=sh('90-day plan','90-day plan','Put your start date in the yellow cell. Do not pass week 2 with the name until the trademark attorney has answered.',[9,16,80,14,12,36]); put(s,3,['Start',date(2027,1,11)],{1:'mmm d, yyyy'},(1,)); hd(s,5,['Week','Week starting','What to finish','Area','Done','Notes'])
for k,(w_,t,a) in enumerate(PLAN): put(s,6+k,[w_,f'=$B$3+(A{6+k}-1)*7',t,a,None,None],{1:'mmm d'},(4,5))
v=DataValidation(type='list',formula1='"Yes,Started,No"'); s.add_data_validation(v); v.add(f'E6:E{5+len(PLAN)}'); s.freeze_panes='A6'
# --- social
s=sh('Social posts','36 posts for 12 weeks','Replace everything in [brackets]. Use only your own real photos, with written permission from clients and staff.',[8,10,13,40,90,12]); hd(s,4,['Week','Type','Where','Picture','Caption','Posted'])
for k,x in enumerate(SOCIAL): put(s,5+k,list(x)+[None],None,(5,))
s.freeze_panes='A5'
s=sh('Deadlines','Dates that repeat','Put these in your phone calendar. Confirm with your accountant each year.',[46,78,52]); hd(s,4,['When','What','Where I checked'])
for k,(a,t,u) in enumerate(DEAD): put(s,5+k,[a,t,u or 'General rule, not looked up. Ask your accountant'])
wb.properties.title='Gleamup workbook'; wb.properties.creator='Gleamup'; wb.save(sys.argv[1])
