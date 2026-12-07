# -*- coding: utf-8 -*-
"""生成 data/ 下的 CSV 与 JSON（可重复运行，输出确定）。"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

# ---------------- 来源登记 ----------------
SOURCES = [
    ("S01","Nexudus","帮助中心","Contracts","https://learn.nexudus.com/platform/finance/contracts","合同对象、6 种合同状态、主合同、起租日规则"),
    ("S02","Nexudus","帮助中心","Bookings","https://learn.nexudus.com/platform/operations/bookings","9 种预订状态、资源确认、会议室按量"),
    ("S03","Nexudus","帮助中心","Floor plans","https://learn.nexudus.com/platform/billing/floor-plans","场地/楼层/平面图/单元类型/In service"),
    ("S04","Nexudus","帮助中心","Credits","https://learn.nexudus.com/platform/billing/credits","time/money/printing credit 抵扣"),
    ("S05","Nexudus","帮助中心","Reports","https://learn.nexudus.com/platform/analytics/reports","Occupancy/Debtors/upcoming renewals 等报表"),
    ("S06","Nexudus","帮助中心","Visitors","https://learn.nexudus.com/platform/operations/visitors","访客类型/7 种访客状态/check-in code"),
    ("S07","Nexudus","API文档","Get coworker contracts","https://learn.nexudus.com/rest-api/billing/get-coworkercontracts","合同 API 字段与 Active 系统管理"),
    ("S08","Nexudus","帮助中心","Access control","https://learn.nexudus.com/integrations/access-control/overview","门禁连接器与 Custom Access Control API"),
    ("S09","Nexudus","帮助中心","Payment gateways","https://learn.nexudus.com/integrations/payment-gateways","Stripe/GoCardless/PayPal 等支付方式"),
    ("S10","Nexudus","帮助中心","Passport","https://learn.nexudus.com/passport/overview","iOS/Android 会员 App 能力"),
    ("S11","Nexudus","帮助中心","Plans","https://learn.nexudus.com/platform/billing/plans","计划价格/周期/计费日/附加发票"),
    ("S12","Nexudus","帮助中心","Invoices","https://learn.nexudus.com/platform/finance/invoices","自动出账、6 种发票状态、到期扣款"),
    ("S13","OfficeRnD","帮助中心","Flex resource statuses","https://help.officernd.com/en/articles/277205-flex-resource-statuses","6 种资源状态定义与推导"),
    ("S14","OfficeRnD","帮助中心","Create a contract","https://help-flex.officernd.com/en/articles/670936-create-a-contract","合同类型/签署方/billing plan/资源"),
    ("S15","OfficeRnD","帮助中心","Track contract stages and statuses","https://help-flex.officernd.com/en/articles/248590-track-a-contract-through-its-stages-and-statuses","status 与 stage 两套标签、续约流程"),
    ("S16","OfficeRnD","帮助中心","AR Aging dashboard","https://help-flex.officernd.com/en/articles/248663-data-hub-ar-aging-dashboard","四桶账龄、部分付款、Top 20"),
    ("S17","OfficeRnD","帮助中心","Set up booking policies","https://help.officernd.com/en/articles/248555-flex-set-up-booking-policies","审批/缓冲/时长/check-in/no-show"),
    ("S18","OfficeRnD","帮助中心","Booking credits explained","https://help-flex.officernd.com/en/articles/248557-booking-credits-explained","credit=1 小时、0.25 取整、coins"),
    ("S19","OfficeRnD","帮助中心","Door access integrations","https://help-flex.officernd.com/en/articles/249032-door-access-integrations","Integration Hub 门禁授权模型"),
    ("S20","OfficeRnD","帮助中心","Member portal support tickets","https://help-flex.officernd.com/en/articles/284887-member-portal-submit-and-review-support-tickets","报修工单分类/严重度/状态"),
    ("S21","OfficeRnD","帮助中心","Contracts overview dashboard","https://help-flex.officernd.com/en/articles/264456-data-hub-contracts-overview-dashboard","New/Active/Ending 合同指标"),
    ("S22","OfficeRnD","API文档","Contracts API v2","https://developer.officernd.com/reference/contractscontroller_additem_apiv2","合同 API 端点与组织范围"),
    ("S23","OfficeRnD","帮助中心","Occupancy dashboard","https://help.officernd.com/en/articles/248500-data-hub-occupancy-overview-dashboard","出租率仪表盘"),
    ("S24","OfficeRnD","帮助中心","Automatically collect payments","https://help-flex.officernd.com/en/articles/658978-start-automatically-collecting-payments-from-members","支付网关自动收款"),
    ("S25","OfficeRnD","API文档","API v2 migration guide","https://developer.officernd.com/docs/api-v2-migration-guide","v1 到 v2 迁移"),
    ("S26","Cobot","帮助中心","Member invoicing","https://helpcenter.cobot.me/en/articles/1269120-member-invoicing","两条出账周期/自动扣款/重试"),
    ("S27","Cobot","帮助中心","Payment reminders","https://helpcenter.cobot.me/en/articles/9553348-payment-reminders","Open/Paid/Late、提醒记录"),
    ("S28","Cobot","帮助中心","Booking calendar","https://helpcenter.cobot.me/en/articles/6290800-cobot-s-booking-calendar","资源预订/重复预订/取消期"),
    ("S29","Cobot","帮助中心","Membership cancellations","https://helpcenter.cobot.me/en/articles/642096-managing-membership-cancelations-and-deletions","未来结束日/按比例/不退款"),
    ("S30","Cobot","帮助中心","Analytics overview","https://helpcenter.cobot.me/en/articles/4993224-analytics-overview","四张核心报表与收入口径"),
    ("S31","Cobot","帮助中心","Door access integrations","https://helpcenter.cobot.me/en/articles/5296973-door-access-integrations","Kisi/SALTO/tapkey 等门禁"),
    ("S32","Cobot","帮助中心","Wi-Fi RADIUS","https://helpcenter.cobot.me/en/articles/4872927-setting-up-wifi-radius","RADIUS/captive portal"),
    ("S33","Cobot","帮助中心","Time passes","https://helpcenter.cobot.me/en/articles/4917977-time-passes","小时/半天/全天次数包"),
    ("S34","Cobot","API文档","Resources API","https://dev.cobot.me/api-docs/resources","资源字段 hidden/can_book/时长"),
    ("S35","Cobot","API文档","Memberships API","https://dev.cobot.me/api-docs/memberships","会员查询/取消/恢复/删除"),
    ("S36","Cobot","API文档","Bookings API","https://dev.cobot.me/api-docs/bookings","预订 CRUD、无状态字段"),
    ("S37","Cobot","帮助中心","Checking in members and guests","https://helpcenter.cobot.me/en/articles/642124-checking-in-members-guests","到店 guest 登记与 day pass"),
    ("S38","OfficeRnD","帮助中心","Invite guests to a booking","https://help-flex.officernd.com/en/articles/867926-member-portal-invite-guests-and-visitors-to-a-booking","会员邀请访客/前台签到"),
    ("S39","OfficeRnD","帮助中心","Mobile Apps collection","https://help-flex.officernd.com/en/collections/610381-mobile-apps","官方移动 App 文档集"),
    ("S40","Nexudus","帮助中心","Member portal Help Desk","https://learn.nexudus.com/member-portal/dashboard/help-desk","会员门户报修工单"),
]
ACCESS = "2026-12-07"

def write_csv(name, header, rows):
    with (DATA / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

src_rows = [(s[0], s[1], s[2], s[3], s[4], ACCESS, s[5], "官方公开页面") for s in SOURCES]
write_csv("sources.csv", ["source_id","product","source_type","title","url","access_date","used_for","note"], src_rows)
(DATA / "sources.json").write_text(json.dumps([dict(zip(["source_id","product","source_type","title","url","access_date","used_for","note"], r)) for r in src_rows], ensure_ascii=False, indent=2), encoding="utf-8")

# ---------------- 统一房态对照表 ----------------
STATES = [
    # Nexudus
    ("Nexudus","S1","空置","无 Active 合同 + item In service + 无未取消预订","单元可分配、可预订","无生效合同、无占位预订、In service 为真","S2,S3,S6","S01|S02|S03","Nexudus 无单一房态字段，由合同、预订与 In service 推导"),
    ("Nexudus","S2","预留","Tentative 预订（资源 Requires confirmation）","已被预订占位，等待确认，不计费","可预订资源收到预订且需管理员确认","S4,S1","S02","仅对可预订资源成立；合同占用不进入此状态"),
    ("Nexudus","S3","已签约待入驻","合同 Active 且 Start date 在未来","合同已生效，起租日未到","合同已签、起租日晚于今天","S4,S5,S1","S01","未来起租合同只能分配到起租日空闲的 unit"),
    ("Nexudus","S4","在租","合同 Active 且已过起租日、未到结束日","客户正在使用该单元","合同 Active，起租日不晚于今天，结束日晚于今天","S5,S6,S1","S01","合同 Active 期间平面图 item 显示 occupied"),
    ("Nexudus","S5","即将到期","合同 Active 且结束日进入提醒窗口","合同即将结束，待续约","结束日减今天小于等于提醒窗口（建议 30 天）","S4,S1","S01|S05","用 upcoming renewals 报表提示，系统无独立状态"),
    ("Nexudus","S6","维修停用","item 取消 In service","不可分配、不可预订","运营将 item 置为停用或维修","S1,S3","S03","停用是 item 级标记，不是合同状态"),
    # OfficeRnD
    ("OfficeRnD","S1","空置","Available","今天及以后没有 membership","无当前 membership 且无未来占用","S2,S3,S6","S13","无当前及未来占用"),
    ("OfficeRnD","S2","预留","Reserved","未来起租，今天仍可用","存在未来起租 membership，当前无占用","S3,S4,S1","S13","与 Available 的区别是已有未来合同"),
    ("OfficeRnD","S3","已签约待入驻","Unavailable（起租日在未来）+ 合同 Signed","已签约但尚未到起租日","合同 Signed，start date 在未来","S4,S5,S1","S13|S14","Unavailable 也用于已结束，需结合合同判断"),
    ("OfficeRnD","S4","在租","Occupied","membership 无结束日或结束日超过 90 天","有当前 membership，结束日大于 90 天或无结束日","S5,S6,S1","S13","90 天阈值可按业务调整"),
    ("OfficeRnD","S5","即将到期","Available Soon","membership 在 90 天内结束，且之后无其他 membership","结束日距今小于等于 90 天且无后续 membership","S4,S1","S13","若之后还有 membership 则仍为 Occupied"),
    ("OfficeRnD","S6","维修停用","无独立维修枚举，用 Unavailable 或隐藏资源近似","资源不可用","运营人工置为不可用","S1","S13","文档未给维修停用枚举，建议本项目单独建停用标记"),
    # Cobot
    ("Cobot","S1","空置","can_book=true 且无未来预订、无有效 membership","资源可被预订","资源可预订且无占用","S2,S3,S6","S34|S35","无楼层与单元层级"),
    ("Cobot","S2","预留","未来 from/to 预订记录","时段已被预订","存在未来预订记录","S4,S1","S36","无待确认状态，创建即占用；取消即删除"),
    ("Cobot","S3","已签约待入驻","membership 未来开始","会员已创建但未到开始日","membership start date 在未来","S4,S5,S1","S35|S29","无合同对象，membership 是计费主体"),
    ("Cobot","S4","在租","membership 有效","会员正在计费","membership 在有效期内","S5,S6,S1","S35","以 membership 有效期判定"),
    ("Cobot","S5","即将到期","membership 已设未来结束日或已取消待结束","会员将在结束日终止","membership 有 cancel_at 或取消记录","S4,S1","S29","取消保留历史，到期前继续有效"),
    ("Cobot","S6","维修停用","hidden=true 或 can_book=false","资源隐藏或禁止预订","运营关闭可预订开关","S1","S34","hidden 仅隐藏，can_book=false 时预订返回 403，无维修语义"),
]
write_csv("state_enums.csv", ["product","state_code","state_zh","native_ref","meaning","entry_criteria","next_states","source_ids","note"], STATES)
state_json = {}
for r in STATES:
    state_json.setdefault(r[0], []).append(dict(zip(["state_code","state_zh","native_ref","meaning","entry_criteria","next_states","source_ids","note"], r[1:])))
(DATA / "state_enums.json").write_text(json.dumps(state_json, ensure_ascii=False, indent=2), encoding="utf-8")

# ---------------- 各产品原生枚举 ----------------
NATIVE = [
    ("OfficeRnD","Resource","Available","今天及以后无 membership","Reserved,Unavailable,Occupied,Available Soon","S13"),
    ("OfficeRnD","Resource","Occupied","membership 无结束日或结束日超过 90 天","Available Soon,Unavailable","S13"),
    ("OfficeRnD","Resource","Available Soon","membership 90 天内结束且之后无其他 membership","Occupied,Unavailable","S13"),
    ("OfficeRnD","Resource","Reserved","未来起租、今天仍可用","Occupied,Unavailable","S13"),
    ("OfficeRnD","Resource","Unavailable","起租日在未来或结束日已过","Available,Reserved","S13"),
    ("OfficeRnD","Resource","Interest","已记录商机并锁定资源","Reserved,Available","S13"),
    ("OfficeRnD","Contract status","Draft","草稿","Not Signed,Canceled","S15"),
    ("OfficeRnD","Contract status","Not Signed","待签署","Signed,Canceled","S15"),
    ("OfficeRnD","Contract status","Signed","已签署","Terminated,Canceled","S15"),
    ("OfficeRnD","Contract status","Canceled","已取消","","S15"),
    ("OfficeRnD","Contract status","Terminated","已终止","","S15"),
    ("OfficeRnD","Contract stage","Active","履约中","Up for renewal,Notice Served,Expired,Terminated","S15"),
    ("OfficeRnD","Contract stage","Up for renewal","进入续约窗口","Not Renewed,Notice Served,Expired","S15"),
    ("OfficeRnD","Contract stage","Not Renewed","通知期内未续约","Notice Served,Expired","S15"),
    ("OfficeRnD","Contract stage","Notice Served","已发退租通知","Expired,Terminated","S15"),
    ("OfficeRnD","Contract stage","Expired","已到期","","S15"),
    ("OfficeRnD","Contract stage","Terminated","已终止","","S15"),
    ("Nexudus","Contract","Active","生效中","Paused,Frozen,Suspended,Cancelled,Inactive","S01"),
    ("Nexudus","Contract","Inactive","未开始或已不再运行","Active","S01"),
    ("Nexudus","Contract","Paused","暂停且无下次发票日","Active,Cancelled","S01"),
    ("Nexudus","Contract","Frozen","冻结","Active,Cancelled","S01"),
    ("Nexudus","Contract","Suspended","挂起","Active,Cancelled","S01"),
    ("Nexudus","Contract","Cancelled","已取消","","S01"),
    ("Nexudus","Booking","Tentative","等待管理员确认，占位不计费","Confirmed,Cancelled,Void","S02"),
    ("Nexudus","Booking","Confirmed","已确认","Charged,Invoiced,Paid,Cancelled","S02"),
    ("Nexudus","Booking","Charged","已入账未开票","Invoiced,Paid,Credited","S02"),
    ("Nexudus","Booking","Invoiced","已开票","Paid,Credited","S02"),
    ("Nexudus","Booking","Paid","已支付","Credited","S02"),
    ("Nexudus","Booking","Credited","已用额度抵扣","","S02"),
    ("Nexudus","Booking","Draft","草稿","Confirmed,Cancelled","S02"),
    ("Nexudus","Booking","Void","作废","","S02"),
    ("Nexudus","Booking","Cancelled","已取消","","S02"),
    ("Cobot","Implicit","可预订","can_book=true 且未隐藏","预订,隐藏","S34"),
    ("Cobot","Implicit","隐藏","hidden=true，仅不出现在列表","可预订","S34"),
    ("Cobot","Implicit","禁止预订","can_book=false，预订返回 403","可预订","S34"),
    ("Cobot","Implicit","会员有效","membership 在有效期内","取消待结束,已结束","S35"),
    ("Cobot","Implicit","取消待结束","已取消但保留至结束日","已结束","S29"),
    ("Cobot","Implicit","已结束","membership 到期或被删除","","S35"),
]
write_csv("native_enums.csv", ["product","enum_scope","native_value","meaning","next_values","source_ids"], NATIVE)

# ---------------- 功能对比矩阵 ----------------
FEATURES = [
    ("F01","空间资源模型","场地→楼层→单元→可预订资源","支持，Location 可嵌套，每层平面图，item 类型含 Dedicated desk/Hot-desk/Office/Room","支持，Location→Floor→Resource，Resource 可绑平面图 shape 或 Space Type","部分，只有 Resource 与资源类型；楼层/平面图/单元层级未公开","S03|S13|S34"),
    ("F02","空间资源模型","单元与合同绑定","支持，合同可含办公室/工位 unit，Active 期间占用","支持，Lease/License 合同可含 office/desk/resource","未公开，membership/plan 无固定工位字段","S01|S14|S35"),
    ("F03","预订","会议室/工位按时段预订","支持，会员在门户/平面图选资源","支持，Meeting Room/Desk 按政策预订","支持，会议室/工位/设备按小时或固定价","S02|S17|S28"),
    ("F04","预订","预订需管理员审批","支持，Resource 设 Requires confirmation 后预订进 Tentative","支持，booking policy 可要求管理员审批","未公开，未见审批策略或待确认状态","S02|S17|S28"),
    ("F05","预订","取消/改期规则","支持，按状态流转取消、可转资源","支持，政策限制内改期/取消，可设 no-show 释放","支持，cancellation_period 内会员可改删，管理员不受限","S02|S17|S34"),
    ("F06","CRM","企业/联系人档案","支持，Coworkers 与 CRM，member/contact 由合同区分","支持，Companies/Members/Contacts","支持，Members & Contacts；销售管道未公开","S01|S14|S35"),
    ("F07","合同","会员计划/价格模板","支持，plan 定义价格、周期、福利","支持，billing plan 定义价格与周期","支持，membership plan 定义价格与周期","S11|S14|S33"),
    ("F08","合同","附加项/一次性收费","支持，Products/Extra services/预订附加项","支持，one-off billing plan、setup fee","支持，Booking Extras 与一次性费用","S11|S14|S28"),
    ("F09","合同","一家企业多份合同","支持，多合同并行，其中一份主合同","支持，按公司/签署人分别建合同，文档未限数量","未公开，以 membership 为计费单位，无独立合同对象","S01|S14|S29"),
    ("F10","合同","合同状态/期限/续约","支持，6 种合同状态、起止日、续约日与合同日历","支持，status+stage 两套标签，续约需手工建新合同","未公开，无合同对象，仅有 membership 周期","S01|S15|S29"),
    ("F11","计费","预付额度/次数包","支持，time/money/printing credit 与 time passes","支持，booking credits/coins","支持，Time Passes/Prepaid passes","S04|S18|S33"),
    ("F12","计费","后付账期","支持，next invoice date 与 due date，到期扣款","支持，billing plan 月付，发票有 due date","支持，续费日与每月出账日两条周期","S12|S14|S26"),
    ("F13","计费","按量计费-会议室/工时","支持，按预订时长计价并可抵扣 credit","支持，资源费率与 booking credits","支持，按小时或固定价","S02|S17|S28"),
    ("F14","计费","按量计费-打印","支持，printing credit 走打印管理集成","未公开","未公开","S04"),
    ("F15","计费","周期自动出账","支持，合同周期出账与附加发票，每 15 分钟扫描","支持，billing plan 周期生成发票","支持，两条周期自动生成并发送","S12|S14|S26"),
    ("F16","账单","会员查看发票/账单","支持，会员门户与 App 查看/支付发票","支持，会员门户查看与支付","支持，会员门户展示发票","S12|S24|S26"),
    ("F17","账单","逾期催缴","支持，Due 状态、提醒与 Debtors 报表","支持，逾期提醒与失败支付通知","支持，Payment Reminders，Late 为出账后 3 天","S12|S16|S27"),
    ("F18","账单","在线支付/自动扣款","支持，Stripe/GoCardless/PayPal，到期自动扣","支持，连接网关自动收款","支持，自动支付方式，失败重试 3 次","S09|S24|S26"),
    ("F19","门户","会员自助门户","支持，Members Portal","支持，Member Portal","支持，会员门户","S10|S38|S26"),
    ("F20","门户","原生移动 App","支持，Passport iOS/Android","支持，官方 Mobile Apps 文档集","未公开，本次资料未见原生 App","S10|S39"),
    ("F21","门户","访客邀请/到访管理","支持，Visitors、booking guest、tour，生成 check-in code","支持，Visitor Hub，会员可在预订中邀请访客","部分，到店 guest check-in 与 External Bookings；在线邀请未公开","S06|S38|S37"),
    ("F22","集成","门禁集成","支持，厂商连接器与 Custom Access Control API","支持，Integration Hub，OfficeRnD 为授权事实源","支持，Kisi/SALTO KS/tapkey 等","S08|S19|S31"),
    ("F23","集成","Wi-Fi/网络集成","支持，MikroTik/Layer8/Nexudus Connect","未公开","支持，RADIUS/captive portal","S08|S32"),
    ("F24","报表","出租率","支持，Occupancy 按工位/办公室/公司/区域/计划/资源","支持，Occupancy 仪表盘","未公开，四张核心报表不含出租率","S05|S23|S30"),
    ("F25","报表","即将到期合同","支持，Members & Contacts 的 upcoming renewals 与合同日历","支持，Contracts Overview 的 Ending/Up for renewal","未公开，仅有会员取消记录","S05|S21|S30"),
    ("F26","报表","应收账龄","支持，Debtors 未付/逾期/欠款时长","支持，AR Aging 1-30/31-60/61-90/90+","未公开，有 Late 与提醒，无账龄报表","S05|S16|S30"),
    ("F27","集成","开放 API/Webhook","支持，REST API 与 WebHooks","支持，API v2 与 webhooks，提供 v1 迁移指南","支持，API v1/v2","S07|S22|S25|S36"),
    ("F28","服务","报修/工单","支持，会员门户 Help Desk","支持，Member Portal Tickets，含分类/严重度/附件","未公开","S40|S20"),
    ("F29","报表","数据导出/自定义分析","支持，Export to Excel 与 Explore/BigQuery","部分，Data Hub 仪表盘；导出方式未公开","未公开","S05|S23|S30"),
    ("F30","空间","多地点/多楼层","支持，Location 可嵌套，每层平面图","支持，Locations 与 Floors","未公开","S03|S13|S34"),
]
write_csv("feature_matrix.csv", ["no","category","feature","nexudus","officernd","cobot","source_ids"], FEATURES)
(DATA / "feature_matrix.json").write_text(json.dumps([dict(zip(["no","category","feature","nexudus","officernd","cobot","source_ids"], r)) for r in FEATURES], ensure_ascii=False, indent=2), encoding="utf-8")

print("sources:", len(src_rows))
print("state rows:", len(STATES))
print("native rows:", len(NATIVE))
print("feature rows:", len(FEATURES))
