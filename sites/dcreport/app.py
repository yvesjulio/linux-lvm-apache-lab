from datetime import datetime, date, timedelta
from zoneinfo import ZoneInfo
from io import BytesIO
from xml.sax.saxutils import escape
from flask import Flask, request, send_file, abort
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
app=Flask(__name__)
app.config['MAX_CONTENT_LENGTH']=32768
FIELDS=[('power','Power, UPS and generator'),('cooling','Room and cooling'),('network','Network'),('servers','Servers'),('storage','Storage'),('alerts','Alerts'),('incidents','Incidents and actions'),('handover','Next-shift handover')]
@app.get('/health')
def health():
    return {'status':'ok','service':'DC Shift Report Generator','student_id':'28213'}
@app.post('/generate')
def generate():
    shift=request.form.get('shift','').strip()
    try:
        day=date.fromisoformat(request.form.get('report_date',''))
    except ValueError:
        abort(400,'Choose a valid reporting date.')
    if shift=='Morning': start,end=f'{day} 07:00',f'{day} 15:00'
    elif shift=='Evening': start,end=f'{day} 15:00',f'{day} 23:00'
    elif shift=='Night': start,end=f'{day-timedelta(days=1)} 23:00',f'{day} 07:00'
    else: abort(400,'Choose a shift.')
    officer=request.form.get('officer','').strip()[:80]
    status=request.form.get('status','').strip()[:350]
    if not officer or not status: abort(400,'Complete engineer and status.')
    values=[(label,request.form.get(key,'').strip()[:350] or 'Not reported') for key,label in FIELDS]
    rows=[('Student ID','28213'),('Report date',str(day)),('Shift',shift),('Start (CAT)',start),('End (CAT)',end),('Shift engineer',officer),('Overall status',status)]+values
    buf=BytesIO()
    doc=SimpleDocTemplate(buf,pagesize=A4,rightMargin=14*mm,leftMargin=14*mm,topMargin=12*mm,bottomMargin=12*mm)
    styles=getSampleStyleSheet()
    title=ParagraphStyle('TitleBlue',parent=styles['Title'],alignment=TA_CENTER,textColor=colors.HexColor('#174b66'),fontSize=16,spaceAfter=6)
    body=ParagraphStyle('Compact',parent=styles['BodyText'],fontSize=8.5,leading=11)
    story=[Paragraph('DATA CENTER / NETWORK / SYSTEM SHIFT REPORT',title),Paragraph('Training example — simulated data only | Ishimwe Yves Julio | Student ID 28213',body),Spacer(1,4*mm)]
    def safe(v): return Paragraph(escape(v).replace('\\n','<br/>'),body)
    table=Table([[Paragraph('<b>'+escape(k)+'</b>',body),safe(v)] for k,v in rows],colWidths=[49*mm,132*mm])
    table.setStyle(TableStyle([('BACKGROUND',(0,0),(0,-1),colors.HexColor('#eaf2f6')),('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#9aa8b2')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
    story += [table,Spacer(1,3*mm),Paragraph('Generated '+datetime.now(ZoneInfo('Africa/Kigali')).strftime('%Y-%m-%d %H:%M CAT')+' · Verify outstanding actions with the next engineer.',body)]
    doc.build(story);buf.seek(0)
    return send_file(buf,mimetype='application/pdf',as_attachment=True,download_name=f'DC_Shift_Report_28213_{shift}_{day}.pdf')
if __name__=='__main__':
    app.run(host='127.0.0.1',port=5000)
