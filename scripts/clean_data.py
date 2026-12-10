import pandas as pd, re, datetime as dt
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter as L
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root/'data/raw/Tweet.xlsx'; out=root/'data/processed/Tweet_cleaned.xlsx'
d=pd.read_excel(src)
t=pd.to_datetime(d.time.astype(str),format='%Y-%m-%d %H:%M %z',errors='coerce',utc=True)
good=d[t.notna()]; bad=d[t.isna()]
wb=load_workbook(src); raw=wb.active
cd=wb.create_sheet('Clean_Data',0); rm=wb.create_sheet('Removed_Rows'); dtb=wb.create_sheet('Date_Table'); nt=wb.create_sheet('Notes',1)
base=list(d.columns); n=len(good); last=n+1
calc=['date','year','month no','month','quarter','weekday no','weekday','hour','is weekday','has media','has hashtag','has link','content category','total clicks','total interactions',
'T2 in filter','T2 impressions helper','T2 ER helper','T2 class','T3 in latest quarter','T4 in filter','T4 interactions helper','T4 class','retweet share','T6 interactions helper','T6 ER helper','T6 rank','T6 class']
head=base+calc; cd.append(head)
c={h:L(i+1) for i,h in enumerate(head)}
rng=lambda h:f'${c[h]}$2:${c[h]}${last}'
for r,(i,row) in enumerate(good.iterrows(),start=2):
    vals=[None if pd.isna(v) else v for v in row[base]]
    vals[1]=str(row['id']); vals[2]=t[i].tz_localize(None).to_pydatetime()
    def f(s): return re.sub(r'\{(.*?)\}',lambda m:f'{c[m[1]]}{r}',s)
    F=['=INT({time})','=YEAR({date})','=MONTH({date})','=TEXT({date},"mmm")','="Q"&ROUNDUP({month no}/3,0)','=WEEKDAY({date},2)','=TEXT({date},"dddd")','=HOUR({time})',
    '=IF({weekday no}<=5,"Yes","No")','=IF(N({media views})+N({media engagements})>0,"Yes","No")','=IF(ISNUMBER(SEARCH("#",{Tweet})),"Yes","No")','=IF(OR(ISNUMBER(SEARCH("http",{Tweet})),ISNUMBER(SEARCH("www.",{Tweet}))),"Yes","No")',
    '=IF(COUNTIF('+f('{has media}:{has link}')+',"Yes")>1,"Mixed Content",IF({has media}="Yes","Media",IF({has link}="Yes","Link",IF({has hashtag}="Yes","Hashtag","Plain Text"))))',
    '={url clicks}+{user profile clicks}+{hashtag clicks}','={likes}+{retweets}+{replies}',
    '=IF(AND({is weekday}="Yes",{hour}>=9,{hour}<17),"Yes","No")','=IF({T2 in filter}="Yes",{impressions},"")','=IF({T2 in filter}="Yes",{engagement rate},"")',
    f'=IF({{T2 in filter}}<>"Yes","",IF({{app opens}}>0,IF({{engagement rate}}>AVERAGE({rng("T2 ER helper")}),"High App Impact","App Interest–Low Engagement"),IF({{impressions}}>MEDIAN({rng("T2 impressions helper")}),"High Organic Reach","Low Performance")))',
    '=IF(AND({year}=2020,{quarter}="Q3"),"Yes","No")','=IF(AND({year}=2020,{month no}>=6,{month no}<=8,{total interactions}>0),"Yes","No")','=IF({T4 in filter}="Yes",{total interactions},"")',
    f'=IF({{T4 in filter}}<>"Yes","",IF({{total interactions}}<MEDIAN({rng("T4 interactions helper")}),"Low Interaction",IF((MAX({{replies}},{{retweets}},{{likes}})-MIN({{replies}},{{retweets}},{{likes}}))/{{total interactions}}<=0.1000001,"Balanced Interaction",IF({{replies}}=MAX({{replies}},{{retweets}},{{likes}}),"Conversation Driven",IF({{retweets}}=MAX({{replies}},{{retweets}},{{likes}}),"Virality Driven","Popularity Driven")))))',
    '=IF({total interactions}>0,{retweets}/{total interactions},"")','=IF({is weekday}="Yes",{total interactions},"")','=IF({is weekday}="Yes",{engagement rate},"")',
    f'=IF({{is weekday}}<>"Yes","",COUNTIFS({rng("is weekday")},"Yes",{rng("total interactions")},">"&{{total interactions}})+COUNTIFS({rng("is weekday")},"Yes",{rng("total interactions")},{{total interactions}},{rng("impressions")},">"&{{impressions}})+1)',
    f'=IF({{is weekday}}<>"Yes","",IF(AND({{total interactions}}>AVERAGE({rng("T6 interactions helper")}),{{engagement rate}}<AVERAGE({rng("T6 ER helper")})),"High Volume–Low Efficiency",IF({{total interactions}}=0,"Other",IF({{retweet share}}>AVERAGEIFS({rng("retweet share")},{rng("is weekday")},"Yes"),"Highly Shareable",IF({{replies}}=MAX({{replies}},{{retweets}},{{likes}}),"Conversation Driven",IF(AND({{likes}}=MAX({{replies}},{{retweets}},{{likes}}),{{engagement rate}}>AVERAGE({rng("T6 ER helper")})),"Highly Popular","Other"))))))']
    cd.append(vals+[f(x) for x in F])
    cd[f'{c["time"]}{r}'].number_format='yyyy-mm-dd hh:mm'; cd[f'{c["date"]}{r}'].number_format='yyyy-mm-dd'
    cd[f'{c["engagement rate"]}{r}'].number_format=cd[f'{c["retweet share"]}{r}'].number_format=cd[f'{c["T6 ER helper"]}{r}'].number_format=cd[f'{c["T2 ER helper"]}{r}'].number_format='0.00%'
rm.append(['original row']+base)
for i,row in bad.iterrows(): rm.append([i+2]+[None if pd.isna(v) else (str(v) if k=='id' else v) for k,v in row.items()])
dtb.append(['Date','Year','Month No','Month','Quarter','Weekday No','Weekday'])
for k in range(366):
    x=dt.datetime(2020,1,1)+dt.timedelta(k); r=k+2
    dtb.append([x,f'=YEAR(A{r})',f'=MONTH(A{r})',f'=TEXT(A{r},"mmm")',f'="Q"&ROUNDUP(C{r}/3,0)',f'=WEEKDAY(A{r},2)',f'=TEXT(A{r},"dddd")']); dtb.cell(r,1).number_format='yyyy-mm-dd'
for row in [['Topic','Note'],
['Cleaning',f'{len(bad)} rows with a missing or invalid date moved to Removed_Rows. Original sheet is unchanged.'],
['Time zone','UTC, as in the source. Business hours are 09:00 to 16:59.'],
['Media','Yes if media views or media engagements are above 0 (no media column in source).'],
['Link','Based on tweet text only. None found.'],
['User profile','Not in the source. Nothing was invented; use id in Task 6.'],
['Task 2','Average engagement rate and median impressions use the filtered tweets only.'],
['Task 4 priority','Low Interaction, then Balanced, then largest share. Ties: Replies, Retweets, Likes. Median uses the filtered tweets.'],
['Task 6 priority','High Volume–Low Efficiency, Highly Shareable, Conversation Driven, Highly Popular, Other. High volume = above weekday average interactions. Rank ties go to higher impressions.'],
['Tasks 1, 3, 5','Classifications apply to categories, days and months, so build them as measures in your charting tool.'],
['Filters','The classifications are fixed to the filters above and do not change with chart slicers. Helper columns support the formulas.']]: nt.append(row)
for ws in [cd,nt,rm,dtb]:
    for x in ws[1]: x.font=Font(name='Arial',bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='1F4E78')
    for row in ws.iter_rows(min_row=2):
        for x in row: x.font=Font(name='Arial')
    ws.freeze_panes='A2'
    for i in range(1,ws.max_column+1): ws.column_dimensions[L(i)].width=18
cd.column_dimensions['A'].width=50; cd.auto_filter.ref=cd.dimensions
nt.column_dimensions['B'].width=100
for row in nt.iter_rows():
    for x in row: x.alignment=Alignment(wrap_text=True,vertical='top')
wb.save(out)
