import os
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
PDF_PATH = ROOT / 'UK_Train_Rides_Insights.pdf'
IMAGE_DIR = ROOT / 'report_images'
IMAGE_DIR.mkdir(exist_ok=True)


def create_charts(df):
    purchase = df['Purchase Type'].value_counts().sort_index()
    fig1, axes = plt.subplots(1, 2, figsize=(12, 4.5))
    sns.barplot(x=purchase.index, y=purchase.values, hue=purchase.index, dodge=False, palette='Set2', ax=axes[0], legend=False)
    axes[0].set_title('Purchase Channel Mix', fontsize=12)
    axes[0].set_ylabel('Transactions')
    axes[0].set_xlabel('Purchase Type')
    for container in axes[0].containers:
        axes[0].bar_label(container, padding=3, fontsize=9)

    top_reasons = df['Reason for Delay'].dropna().astype(str).str.strip()
    top_reasons = top_reasons[top_reasons != 'nan']
    reason_counts = top_reasons.value_counts().head(6)
    sns.barplot(x=reason_counts.values, y=reason_counts.index, hue=reason_counts.index, dodge=False, palette='Set2', ax=axes[1], legend=False)
    axes[1].set_title('Top Delay Reasons', fontsize=12)
    axes[1].set_xlabel('Count')
    axes[1].set_ylabel('Reason')
    for container in axes[1].containers:
        axes[1].bar_label(container, padding=3, fontsize=9)
    fig1.tight_layout()
    fig1.savefig(IMAGE_DIR / 'chart_mix.png', dpi=200, bbox_inches='tight')
    plt.close(fig1)

    fig2, axes2 = plt.subplots(1, 2, figsize=(12, 4.5))
    sns.histplot(df['Price'], bins=25, kde=True, color='#4CAF50', edgecolor='black', ax=axes2[0])
    axes2[0].set_title('Ticket Price Distribution', fontsize=12)
    axes2[0].set_xlabel('Price (£)')
    axes2[0].set_ylabel('Frequency')

    class_counts = df['Ticket Class'].value_counts()
    sns.barplot(x=class_counts.index, y=class_counts.values, hue=class_counts.index, dodge=False, palette='Set2', ax=axes2[1], legend=False)
    axes2[1].set_title('Ticket Class Split', fontsize=12)
    axes2[1].set_xlabel('Ticket Class')
    axes2[1].set_ylabel('Passengers')
    for container in axes2[1].containers:
        axes2[1].bar_label(container, padding=3, fontsize=9)
    fig2.tight_layout()
    fig2.savefig(IMAGE_DIR / 'chart_pricing.png', dpi=200, bbox_inches='tight')
    plt.close(fig2)

    fig3, axes3 = plt.subplots(1, 2, figsize=(12, 4.7))
    station_counts = df['Departure Station'].value_counts().head(8)
    sns.barplot(x=station_counts.values, y=station_counts.index, hue=station_counts.index, dodge=False, palette='Set2', ax=axes3[0], legend=False)
    axes3[0].set_title('Top Departure Stations', fontsize=12)
    axes3[0].set_xlabel('Passengers')
    axes3[0].set_ylabel('Station')
    for container in axes3[0].containers:
        axes3[0].bar_label(container, padding=3, fontsize=9)

    railcard_counts = df['Railcard'].value_counts(dropna=False)
    sns.barplot(x=railcard_counts.index.astype(str), y=railcard_counts.values, hue=railcard_counts.index.astype(str), dodge=False, palette='Set2', ax=axes3[1], legend=False)
    axes3[1].set_title('Railcard Usage Distribution', fontsize=12)
    axes3[1].set_xlabel('Railcard Type')
    axes3[1].set_ylabel('Passengers')
    for container in axes3[1].containers:
        axes3[1].bar_label(container, padding=3, fontsize=9)
    fig3.tight_layout()
    fig3.savefig(IMAGE_DIR / 'chart_demand.png', dpi=200, bbox_inches='tight')
    plt.close(fig3)

    fig4, axes4 = plt.subplots(1, 2, figsize=(12, 4.6))
    journey_status = df['Journey Status'].value_counts()
    sns.barplot(x=journey_status.index, y=journey_status.values, hue=journey_status.index, dodge=False, palette='Set2', ax=axes4[0], legend=False)
    axes4[0].set_title('Journey Status', fontsize=12)
    axes4[0].set_ylabel('Trips')
    for container in axes4[0].containers:
        axes4[0].bar_label(container, padding=3, fontsize=9)

    ticket_type = df['Ticket Type'].value_counts().head(7)
    sns.barplot(x=ticket_type.index, y=ticket_type.values, hue=ticket_type.index, dodge=False, palette='Set2', ax=axes4[1], legend=False)
    axes4[1].set_title('Ticket Type Mix', fontsize=12)
    axes4[1].set_ylabel('Tickets')
    for container in axes4[1].containers:
        axes4[1].bar_label(container, padding=3, fontsize=9)
    fig4.tight_layout()
    fig4.savefig(IMAGE_DIR / 'chart_journey.png', dpi=200, bbox_inches='tight')
    plt.close(fig4)


def add_section_title(story, title, styles):
    story.append(Paragraph(title, styles['Heading2']))
    story.append(Spacer(1, 0.08 * inch))


def build_pdf(df):
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle('CustomTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=22, textColor='#0B3D91', leading=28, alignment=1))
    styles.add(ParagraphStyle('CustomSubTitle', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, textColor='#4F4F4F', leading=12, alignment=1))
    styles.add(ParagraphStyle('CustomBody', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, leading=14, textColor='#1F1F1F'))
    styles.add(ParagraphStyle('CustomBullet', parent=styles['BodyText'], fontName='Helvetica', fontSize=10, leading=15, leftIndent=18, bulletIndent=12, spaceAfter=6))
    styles.add(ParagraphStyle('CustomNote', parent=styles['BodyText'], fontName='Helvetica', fontSize=9, leading=12, textColor='#4F4F4F', alignment=1))

    title_style = styles['CustomTitle']
    subtitle_style = styles['CustomSubTitle']
    body_style = styles['CustomBody']
    bullet_style = styles['CustomBullet']
    note_style = styles['CustomNote']

    total_rows = len(df)
    online_share = round((df['Purchase Type'].eq('Online').mean() * 100), 1)
    online_count = int(df['Purchase Type'].eq('Online').sum())
    station_share = round((df['Purchase Type'].eq('Station').mean() * 100), 1)
    railcard_missing = round((df['Railcard'].isna().mean() * 100), 1)
    delayed_share = round((df['Journey Status'].eq('Delayed').mean() * 100), 1)
    cancelled_share = round((df['Journey Status'].eq('Cancelled').mean() * 100), 1)
    average_price = round(df['Price'].mean(), 2)
    median_price = round(df['Price'].median(), 2)
    standard_share = round((df['Ticket Class'].eq('Standard').mean() * 100), 1)
    first_class_share = round((df['Ticket Class'].eq('First Class').mean() * 100), 1)
    top_station = df['Departure Station'].value_counts().idxmax()
    top_station_count = df['Departure Station'].value_counts().max()
    top_reason = df['Reason for Delay'].dropna().astype(str).str.strip()
    top_reason = top_reason[top_reason != 'nan']
    dominant_reason = top_reason.value_counts().idxmax()
    dominant_reason_count = int(top_reason.value_counts().max())
    busiest_day = df['Date of Journey'].dt.day_name().value_counts().idxmax()

    story = []
    story.append(Paragraph('UK Train Rides', title_style))
    story.append(Paragraph('Exploratory Data Analysis • Rail Operations & Customer Experience', subtitle_style))
    story.append(Spacer(1, 0.2 * inch))

    intro = (
        'This report examines the behavior of 31,653 rail journeys across ticketing, pricing, reliability, and station demand. '
        'The goal is not simply to summarize the data, but to translate the patterns into actionable business insight for operators, '
        'marketing teams, and service improvement strategies in a highly competitive transport environment.'
    )
    story.append(Paragraph(intro, body_style))
    story.append(Spacer(1, 0.2 * inch))

    kpi_data = [
        ['Metric', 'Value'],
        ['Total journeys', f'{total_rows:,}'],
        ['Online sales', f'{online_share}% ({online_count:,})'],
        ['Station sales', f'{station_share}%'],
        ['No railcard', f'{railcard_missing}%'],
        ['Average price', f'£{average_price}'],
        ['Delayed trips', f'{delayed_share}%'],
        ['Cancelled trips', f'{cancelled_share}%'],
        ['Top station', f'{top_station}'],
    ]
    kpi_table = Table(kpi_data, colWidths=[2.2 * inch, 2.3 * inch], rowHeights=22)
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0B3D91')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 0.8, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.whitesmoke, colors.white]),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(kpi_table)
    story.append(PageBreak())

    add_section_title(story, '1. Executive Summary', styles)
    story.append(Paragraph(
        'The dataset reveals a network that is digitally active, price-sensitive, and operationally challenged by service reliability. '
        'Most travelers are choosing online booking channels and standard class fares, while a high proportion still travel without a railcard. '
        'This suggests strong digital engagement but a missed opportunity for value-based customer retention.',
        body_style,
    ))
    story.append(Paragraph(
        'At the same time, delayed journeys are a material concern. Even though the majority of trips operate on time, the delay share is large enough to influence customer trust and satisfaction. '
        'The operational story is consistent: a small number of recurring factors drive most disruption, especially signal and infrastructure issues, alongside weather-related disruption.',
        body_style,
    ))
    story.append(Paragraph(
        'The clearest strategic message is that customer convenience and operational resilience must be managed together. '
        'Digital value propositions, smarter ticketing optimization, and reliability improvements are not separate agendas; they are part of the same passenger experience model.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '2. Customer Behaviour and Digital Preference', styles)
    story.append(Paragraph(
        'The customer base is highly oriented toward digital transactions. Online purchasing accounts for 58.5% of all bookings, while station-based transactions remain a meaningful share at 41.5%. '
        'This indicates that digital-first booking is already mainstream, and the rail business should treat mobile and web channels as its primary service surface.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'chart_mix.png'), width=6.6 * inch, height=2.8 * inch))
    story.append(Paragraph(
        'This pattern matters because digital channels create an ideal setting for personalized offers, app reminders, and onboarding prompts. '
        'Travelers who buy online are also more likely to respond to targeted promotions, consent-based communication, and loyalty mechanisms.',
        body_style,
    ))
    story.append(Paragraph(
        'A second insight is that the customer mix is not strongly premium. Standard class dominates at 90.3%, while First Class remains limited to 9.7%. '
        'This tells us the network serves a broad commuter and value-seeking base. Pricing and service design should therefore avoid over-indexing on premium features without retaining broad accessibility.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '3. Ticketing, Fare Structure, and Value Perception', styles)
    story.append(Paragraph(
        f'The mean ticket price is £{average_price}, with a median of £{median_price}. The distribution is highly skewed, which is common in transport pricing: most journeys are relatively inexpensive, but a long upper tail reflects premium routes, business travel, and more expensive fare types. '
        f'In practical terms, most passengers are value-driven, but a smaller segment is willing to pay for flexibility, premium comfort, and convenience.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'chart_pricing.png'), width=6.6 * inch, height=2.8 * inch))
    story.append(Paragraph(
        'Standard class is not only the majority choice; it reflects the operational reality of the network. Most passengers are likely purchasing accessibility-focused or commuter-oriented fares. '
        'However, the business should still segment premium users more thoughtfully, especially where higher-quality service or faster routes generate a premium willingness to pay.',
        body_style,
    ))
    story.append(Paragraph(
        'The most obvious recommendation is to design clearer fare transparency. When passengers are not using a railcard and many are purchasing online, the opportunity is to surface savings at the point of transaction. '
        'A thoughtful prompt that compares “standard fare vs. discounted option” can significantly increase conversion and perceived value.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '4. Railcard Opportunity and Customer Retention', styles)
    story.append(Paragraph(
        f'One of the largest opportunities in the dataset is the absence of railcard adoption. {railcard_missing}% of travelers do not use a railcard, indicating a major gap in discount capture. '
        'For a business looking to balance affordability with revenue quality, this is an important strategic lever. The challenge is not only to offer discounts, but to make them visible and emotionally relevant.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'chart_demand.png'), width=6.6 * inch, height=2.8 * inch))
    story.append(Paragraph(
        'From a marketing standpoint, railcards are not just pricing tools; they are customer relationship instruments. A railcard mindset can help the business understand recurring travelers, encourage repeat purchases, and foster long-term loyalty. '
        'It also supports personalization, because discount eligibility can be aligned with journey type, travel frequency, and station profile.',
        body_style,
    ))
    story.append(Paragraph(
        'A more proactive digital strategy could include real-time savings prompts, bundle offers, and reminder notifications for eligible passengers. '
        'Simple changes in the user experience can produce substantial impact, particularly where customers are already using online booking channels at high volume.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '5. Reliability, Delay Patterns, and Service Trust', styles)
    story.append(Paragraph(
        f'Most journeys are on time, but {delayed_share}% still experience delays and {cancelled_share}% are cancelled. In operational terms, this is a sizable service-risk exposure. '
        'The pattern suggests that while the system is generally stable, the reliability issue is concentrated in a subset of events that have disproportionate impact on trust and repeat behavior.',
        body_style,
    ))
    story.append(Image(str(IMAGE_DIR / 'chart_journey.png'), width=6.6 * inch, height=2.8 * inch))
    story.append(Paragraph(
        f'The most common reason for delay is {dominant_reason}, with {dominant_reason_count} recorded incidents. While this is a dominant signal, the broader delay composition is also shaped by weather, technical issues, staffing strain, and route disruption. '
        'This means the network is not failing on a single dimension; it is impacted by a combination of infrastructure resilience, supply reliability, and weather exposure.',
        body_style,
    ))
    story.append(Paragraph(
        'From an operations perspective, this is a classic prioritization problem. Instead of treating all delay types similarly, leaders should identify the most frequent and high-impact failure points, then target investments accordingly. '
        'The result is better on-time performance, lower customer frustration, and a stronger reputation for reliability.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '6. Station Demand and Network Concentration', styles)
    story.append(Paragraph(
        f'The most active departure station is {top_station}, with {top_station_count} departures in the dataset. This is a strong sign that network demand is highly concentrated around major urban hubs. '
        'The busiest cities and station clusters are the ones where crowding, service reliability, and passenger communication all matter most.',
        body_style,
    ))
    story.append(Paragraph(
        'This concentration has direct strategic implications. Resource planning, staffing decisions, and maintenance windows should prioritize the busiest stations and corridors before secondary or lower-volume locations. '
        'The rail business can improve efficiency by aligning service capacity, ticketing systems, and disruption management around core demand hubs.',
        body_style,
    ))
    story.append(Paragraph(
        'The data also suggests that some stations may need more passenger flow management, especially during commuter peaks. High-density travel windows should be supported by crowding data, platform operations, and flexible service planning to prevent escalating dissatisfaction when demand surges.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '7. Operational Recommendations', styles)
    story.append(Paragraph(
        '1. Digital-first customer journey: continue scaling online purchase channels and connect them to personalized pricing prompts, app notifications, and loyalty mechanics.<br/>'
        '2. Railcard optimization: surface discounts at the point of sale, tailor offers to frequent travelers, and use data-driven prompts to increase adoption.<br/>'
        '3. Delay reduction strategy: direct maintenance and infrastructure investment toward recurring failure points, especially signal and weather-sensitive routes.<br/>'
        '4. Peak-time demand management: redesign station operations and service schedules to distribute traffic more evenly during commuter-heavy periods.<br/>'
        '5. Premium customer segmentation: maintain broad value accessibility while creating more tailored premium offerings for longer-distance and business-oriented journeys.',
        bullet_style,
    ))
    story.append(Paragraph(
        'These recommendations are not isolated tactical actions. They form a cohesive strategy in which customer experience, operational performance, and commercial efficiency are managed together. '
        'In other words, the railway does not need to choose between service quality and revenue; better execution supports both when designed deliberately.',
        body_style,
    ))
    story.append(PageBreak())

    add_section_title(story, '8. Final Strategic Perspective', styles)
    story.append(Paragraph(
        'The broad lesson from this dataset is that rail passengers value convenience, clarity, and reliability. The network is already deeply digital, which is a major advantage. '
        'However, digital convenience alone is not enough; it must be paired with price transparency, proactive service recovery, and a clear operational commitment to reducing delay risk.',
        body_style,
    ))
    story.append(Paragraph(
        'If the business focuses on three themes—digital engagement, discount accessibility, and reliability investment—it can improve both passenger satisfaction and business performance. '
        'That is the real opportunity: not simply moving more passengers, but creating a transport experience that people trust, value, and come back to repeatedly.',
        body_style,
    ))
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph('LinkedIn Summary: Data-driven rail strategy is strongest when it combines digital convenience, value visibility, and service reliability into one seamless customer experience.', note_style))

    doc = SimpleDocTemplate(str(PDF_PATH), pagesize=letter, rightMargin=45, leftMargin=45, topMargin=35, bottomMargin=35)
    doc.build(story)


if __name__ == '__main__':
    df = pd.read_csv(CSV_PATH)
    df['Date of Journey'] = pd.to_datetime(df['Date of Journey'], errors='coerce')
    create_charts(df)
    build_pdf(df)
    print(f'PDF created: {PDF_PATH}')
