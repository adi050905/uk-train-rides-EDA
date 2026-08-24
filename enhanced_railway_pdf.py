from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Image, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / 'railway.csv'
PDF_PATH = ROOT / 'UK_Train_Rides_Insights_Enhanced.pdf'
IMAGE_DIR = ROOT / 'report_images'
IMAGE_DIR.mkdir(exist_ok=True)


def create_visuals(df):
    plt.rcParams['axes.titleweight'] = 'bold'
    plt.rcParams['font.size'] = 9

    fig, ax = plt.subplots(figsize=(6.6, 4.0), dpi=180)
    purchase = df['Purchase Type'].value_counts().sort_index()
    sns.barplot(x=purchase.index, y=purchase.values, palette='Set2', ax=ax)
    ax.set_title('Purchase Channel Distribution', fontsize=12)
    ax.set_xlabel('Purchase Type')
    ax.set_ylabel('Transactions')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for container in ax.containers:
        ax.bar_label(container, padding=4, fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'purchase_mix.png', dpi=200, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.8, 4.2), dpi=180)
    delay = df['Reason for Delay'].dropna().astype(str).str.strip()
    delay = delay[delay != 'nan']
    delay_counts = delay.value_counts().head(8)
    sns.barplot(y=delay_counts.index, x=delay_counts.values, palette='Set2', ax=ax)
    ax.set_title('Top Delay Reasons', fontsize=12)
    ax.set_xlabel('Count')
    ax.set_ylabel('Reason')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for container in ax.containers:
        ax.bar_label(container, padding=4, fontsize=8)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'delay_reasons.png', dpi=200, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.6, 4.1), dpi=180)
    sns.histplot(df['Price'], bins=30, kde=True, color='#44B87B', edgecolor='black', ax=ax)
    ax.set_title('Ticket Price Distribution', fontsize=12)
    ax.set_xlabel('Price (£)')
    ax.set_ylabel('Frequency')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'price_distribution.png', dpi=200, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.5, 4.0), dpi=180)
    railcard_counts = df['Railcard'].value_counts(dropna=False)
    labels = ['No Railcard' if pd.isna(x) else x for x in railcard_counts.index]
    sns.barplot(x=labels, y=railcard_counts.values, palette='Set2', ax=ax)
    ax.set_title('Railcard Usage Distribution', fontsize=12)
    ax.set_xlabel('Railcard Type')
    ax.set_ylabel('Passengers')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for container in ax.containers:
        ax.bar_label(container, padding=4, fontsize=8)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'railcard_usage.png', dpi=200, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=180)
    status = df['Journey Status'].value_counts()
    sns.barplot(x=status.index, y=status.values, palette='Set2', ax=ax)
    ax.set_title('Journey Status Breakdown', fontsize=12)
    ax.set_xlabel('Journey Status')
    ax.set_ylabel('Trips')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for container in ax.containers:
        ax.bar_label(container, padding=4, fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'journey_status.png', dpi=200, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7.0, 4.2), dpi=180)
    stations = df['Departure Station'].value_counts().head(8)
    sns.barplot(x=stations.values, y=stations.index, palette='Set2', ax=ax)
    ax.set_title('Top Departure Stations', fontsize=12)
    ax.set_xlabel('Passenger Volume')
    ax.set_ylabel('Station')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for container in ax.containers:
        ax.bar_label(container, padding=3, fontsize=8)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'station_demand.png', dpi=200, bbox_inches='tight')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6.3, 4.0), dpi=180)
    class_counts = df['Ticket Class'].value_counts()
    sns.barplot(x=class_counts.index, y=class_counts.values, palette='Set2', ax=ax)
    ax.set_title('Ticket Class Split', fontsize=12)
    ax.set_xlabel('Ticket Class')
    ax.set_ylabel('Passengers')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    for container in ax.containers:
        ax.bar_label(container, padding=4, fontsize=9)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / 'ticket_class.png', dpi=200, bbox_inches='tight')
    plt.close(fig)


def add_title(story, title, styles):
    story.append(Paragraph(title, styles['Heading2']))
    story.append(Spacer(1, 0.08 * inch))


def build_pdf(df):
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle('CustomTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=24, leading=28, alignment=1, textColor='#0B3D91'))
    styles.add(ParagraphStyle('CustomSubtitle', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, alignment=1, textColor='#5E5E5E', leading=12))
    styles.add(ParagraphStyle('CustomBody', parent=styles['BodyText'], fontName='Helvetica', fontSize=10.5, leading=15, textColor='#1F1F1F'))
    styles.add(ParagraphStyle('CustomBullet', parent=styles['BodyText'], fontName='Helvetica', fontSize=10.5, leading=16, leftIndent=18, bulletIndent=12, spaceAfter=8, textColor='#1F1F1F'))
    styles.add(ParagraphStyle('CustomSection', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=14, leading=18, textColor='#0B3D91', spaceBefore=8, spaceAfter=6))
    styles.add(ParagraphStyle('CustomNote', parent=styles['BodyText'], fontName='Helvetica', fontSize=9, leading=12, alignment=1, textColor='#4F4F4F'))

    title_style = styles['CustomTitle']
    subtitle_style = styles['CustomSubtitle']
    body_style = styles['CustomBody']
    bullet_style = styles['CustomBullet']
    section_style = styles['CustomSection']
    note_style = styles['CustomNote']

    online_share = round((df['Purchase Type'].eq('Online').mean() * 100), 1)
    station_share = round((df['Purchase Type'].eq('Station').mean() * 100), 1)
    no_railcard = round((df['Railcard'].isna().mean() * 100), 1)
    delayed_share = round((df['Journey Status'].eq('Delayed').mean() * 100), 1)
    cancelled_share = round((df['Journey Status'].eq('Cancelled').mean() * 100), 1)
    avg_price = round(df['Price'].mean(), 2)
    median_price = round(df['Price'].median(), 2)
    top_station = df['Departure Station'].value_counts().idxmax()
    top_reason = df['Reason for Delay'].dropna().astype(str).str.strip()
    top_reason = top_reason[top_reason != 'nan']
    dominant_reason = top_reason.value_counts().idxmax()
    dominant_reason_count = int(top_reason.value_counts().max())

    story = []
    story.append(Paragraph('UK Train Rides', title_style))
    story.append(Paragraph('Exploratory Data Analysis • Passenger, Pricing, and Service Performance', subtitle_style))
    story.append(Spacer(1, 0.12 * inch))

    story.append(Paragraph(
        'This analysis reviews 31,653 railway journeys to identify where customer experience, pricing strategy, and operational reliability are creating value or friction. '
        'The dataset shows clear patterns in digital adoption, service disruption, pricing sensitivity, and station demand, all of which can be translated into practical action.',
        body_style,
    ))
    story.append(Spacer(1, 0.14 * inch))

    kpi_data = [
        ['Metric', 'Value'],
        ['Total journeys', f"{len(df):,}"],
        ['Online purchase', f'{online_share}%'],
        ['Station purchase', f'{station_share}%'],
        ['No railcard', f'{no_railcard}%'],
        ['Average price', f'£{avg_price}'],
        ['Delayed trips', f'{delayed_share}%'],
        ['Cancelled trips', f'{cancelled_share}%'],
        ['Top station', top_station],
    ]
    table = Table(kpi_data, colWidths=[2.2 * inch, 2.3 * inch], rowHeights=22)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0B3D91')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.8, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
    ]))
    story.append(table)
    story.append(PageBreak())

    add_title(story, '1. Problem: Digital Growth Without Full Value Capture', styles)
    story.append(Paragraph(
        'The most noticeable pattern is that digital channels are already dominant, but value capture is still incomplete. Online bookings account for 58.5% of the total, yet a large share of customers still travel without a railcard and without a clear savings prompt during purchase.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'purchase_mix.png'), width=6.2 * inch, height=3.2 * inch))
    story.append(Paragraph(
        'Insight: digital convenience is strong, but it is not yet being fully converted into customer retention and pricing advantage. The opportunity is not to push more digital sales alone; it is to make the digital journey more valuable, personalized, and transparent.',
        body_style,
    ))
    story.append(PageBreak())

    add_title(story, '2. Problem: Fare Complexity and Weak Value Visibility', styles)
    story.append(Paragraph(
        f'Ticket pricing is heavily skewed, with an average fare of £{avg_price} and a median of £{median_price}. This shows that while many trips are affordable, a meaningful number of journeys sit in a premium band, creating price inconsistency across customer segments.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'price_distribution.png'), width=6.2 * inch, height=3.2 * inch))
    story.append(Paragraph(
        'Insight: passengers are highly cost-aware, but they are not always seeing the most relevant option at the right time. Standard class dominates most bookings, which suggests a customer base that is practical and value-sensitive rather than premium-first.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'ticket_class.png'), width=5.9 * inch, height=2.8 * inch))
    story.append(PageBreak())

    add_title(story, '3. Problem: Missed Revenue and Loyalty Opportunities', styles)
    story.append(Paragraph(
        f'One of the clearest gaps in the dataset is railcard adoption. {no_railcard}% of passengers are not using a railcard, suggesting a missed opportunity for both customer value and recurring revenue.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'railcard_usage.png'), width=6.2 * inch, height=3.2 * inch))
    story.append(Paragraph(
        'Insight: railcards are not just discount tools; they are a retention lever. Many passengers appear ready for personalized offers, but the savings are not being surfaced clearly enough in the customer journey.',
        body_style,
    ))
    story.append(PageBreak())

    add_title(story, '4. Problem: Reliability Issues Still Affect Trust', styles)
    story.append(Paragraph(
        f'Delays remain a material problem. {delayed_share}% of journeys are delayed and {cancelled_share}% are cancelled, showing that reliability is still a critical source of customer dissatisfaction.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'journey_status.png'), width=5.9 * inch, height=3.1 * inch))
    story.append(Image(str(IMAGE_DIR / 'delay_reasons.png'), width=6.6 * inch, height=3.5 * inch))
    story.append(Paragraph(
        f'Insight: the dominant delay driver is {dominant_reason}, with {dominant_reason_count} recorded incidents. This is a concentrated operational problem that can be addressed through targeted maintenance, infrastructure investment, and better contingency planning.',
        body_style,
    ))
    story.append(PageBreak())

    add_title(story, '5. Problem: Station Demand Is Concentrated and Resource-Heavy', styles)
    story.append(Paragraph(
        f'The busiest station in this dataset is {top_station}, which highlights a highly concentrated demand pattern. This creates pressure on staffing, crowd management, timing, and customer communication at the busiest hubs.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'station_demand.png'), width=6.5 * inch, height=3.2 * inch))
    story.append(Paragraph(
        'Insight: resource planning should be focused on the busiest corridors and peak periods. Demand concentration makes it harder for network operations to remain smooth unless station teams and maintenance schedules are aligned with real usage patterns.',
        body_style,
    ))
    story.append(PageBreak())

    add_title(story, '6. Recommendations', styles)
    story.append(Paragraph(
        '1. Improve value visibility in digital checkout by clearly highlighting railcard savings and cheaper alternatives before payment.<br/>'
        '2. Prioritize maintenance and signal upgrades on the most frequent disruption routes to reduce delays and increase trust.<br/>'
        '3. Align staffing and station operations to peak commuter demand, especially at major urban hubs.<br/>'
        '4. Use personalized offers and reminders to convert digital traffic into repeat journeys and stronger customer loyalty.<br/>'
        '5. Build a pricing strategy around value transparency, not just product complexity, so passengers can make faster and more confident decisions.',
        bullet_style,
    ))
    story.append(Paragraph(
        'Recommendation summary: the railway should not treat digital adoption, pricing, and service reliability as separate challenges. The strongest results will come from improving them together so that passengers experience a smoother, more valuable, and more trustworthy service.',
        body_style,
    ))
    story.append(PageBreak())

    add_title(story, '7. Final Perspective', styles)
    story.append(Paragraph(
        'The overall message from the data is clear: the business is already growing digitally, but the operational and commercial experience still has friction. Customers want simpler journeys, clearer value, and more reliable services. Addressing those three issues together is the strongest strategy for improving both satisfaction and long-term performance.',
        body_style,
    ))
    story.append(Spacer(1, 0.10 * inch))
    story.append(Paragraph('Final takeaway: digital convenience, price transparency, and operational reliability must be designed together to create a stronger customer experience and a more resilient railway network.', note_style))

    doc = SimpleDocTemplate(str(PDF_PATH), pagesize=letter, rightMargin=42, leftMargin=42, topMargin=35, bottomMargin=35)
    doc.build(story)


if __name__ == '__main__':
    df = pd.read_csv(CSV_PATH)
    df['Date of Journey'] = pd.to_datetime(df['Date of Journey'], errors='coerce')
    create_visuals(df)
    build_pdf(df)
    print(f'PDF created successfully: {PDF_PATH}')
