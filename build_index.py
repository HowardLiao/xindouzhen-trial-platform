#!/usr/bin/env python3
import base64, json, pathlib
root = pathlib.Path(__file__).parent
def b64(p): return "data:image/png;base64," + base64.b64encode((root/p).read_bytes()).decode()

roles = [
 ("boss","決策簽核","Howard","建洲"),("tech","技術負責人","柏凱","元翔、崇緯"),
 ("legal","法遵負責人","Howard","建洲"),("product","產品負責人","欣燁","建洲"),
 ("ops","營運負責人","欣燁","建洲"),("csLead","客服當責者","欣燁","晉杰"),
 ("cs","客服人員","晉杰","玟儀"),("risk","風控負責人","元翔","柏凱"),
 ("finance","金流／財務負責人","建洲","慈汶"),("marketing","行銷／名單負責人","欣燁","建洲"),
 ("store","上架負責人","建洲","Howard"),("admin","行政／公司窗口","建洲","芮郗"),
 ("partnerLead","鑫鬥陣窗口","欣燁","晉杰"),("partner","鑫鬥陣伙伴","欣燁","晉杰"),
 ("qa","測試人員","修哥","待填"),("art","美術","小禎","欣燁"),
]
# section: id,title,gate, items title|A|R
S = [
("A","法遵與消費者保護","法遵",["娛樂定位定案：點數不可兌現、不可轉讓、禁止私下交易|boss|legal","服務條款、遊戲管理規則、退費規則定版|legal|product","隱私權政策與個資蒐集告知（目的、類別、保存、刪除窗口）|legal|admin","定型化契約審閱期與未滿18歲法定代理人同意標示|legal|product","遊戲歷程與牌局紀錄保存至少30日可查詢|legal|tech","廣告與商店文案紅線核對：不出現贏錢、出金、換現金暗示|legal|marketing","責任遊戲：儲值上限、冷靜期、自我限制入口|product|tech","客訴與爭議處理法源與回覆時限寫入SOP|csLead|cs","法遵文件版本管理與簽核留檔|legal|admin",]),
("B","公司品牌與帳號","法遵",["營業登記項目與經營主體確認|boss|admin","平台名稱與商標權利狀態確認|boss|admin","公司網域、官網、客服信箱與電話就緒|admin|tech","Apple組織帳號與D-U-N-S資料補齊送件|store|admin","Google Play組織帳號驗證送件|store|admin","品牌素材定版：鬥陣聯盟遊戲Logo、HZ公司Logo|product|marketing","對外聯絡窗口與媒體／主管機關回應流程|boss|admin","公司文件與印鑑使用授權清單|boss|admin"]),
("C","產品凍結","產品",["試營運遊戲清單凍結（先1–2款）|product|tech","玩法規則、台數與結算表定版公告|product|ops","新手教學與快速配桌流程完成|product|tech","排行榜、任務、送金幣等活動規格凍結|product|ops","已知Bug清單與嚴重度分級、修復排程|tech|product","版本凍結日與變更核准流程|product|tech","測試報告簽核（規則、結算、斷線重連）|tech|qa"]),
("D","技術／SRE／資安","技術",["正式與測試環境分離、版號可追溯|tech|tech","Server authoritative：洗牌、發牌、判定、結算在伺服器|tech|tech","WebSocket連線、斷線重連、牌局恢復|tech|tech","負載測試：同時在線、同時開桌、配桌等待時間|tech|ops","資料庫備份與還原演練完成|tech|tech","監控告警與值班on-call表上線|tech|ops","WAF／DDoS防護、TLS、網域設定|tech|tech","後台MFA、權限分級、操作稽核log|tech|risk","金鑰與密鑰管理（不進版控、不貼聊天）|tech|tech","弱點掃描／滲透測試與修復|tech|risk","回滾方案與停機公告模板演練|tech|ops","RNG與每局事件log可重播查核|risk|tech","春節2/4–2/10研發與維運on-call輪值表（含津貼）|tech|ops"]),
("E","防弊風控","防弊",["多帳號與裝置指紋偵測|risk|tech","同桌串通、故意輸分（chip dumping）偵測|risk|tech","機器人／外掛偵測與處置流程|risk|tech","異常儲值與異常贏分警示門檻|risk|finance","封號、凍結、申訴與解封核准流程|risk|csLead","風控案件日報與誤判回顧|risk|ops","排行榜防刷與異常帳號排除|risk|product","代理／推廣伙伴行為紅線：不兌現、不以輸贏抽成|risk|partnerLead","疑似私下交易通報與證據保全|risk|cs","封死桌內轉幣：全面隨機配桌、禁私密房轉幣|risk|tech","實名手機驗證＋設備限制防刷（防模擬器/多開/腳本農幣）|risk|tech","異常金幣即時凍結SOP（異常轉讓/輸贏異常）|risk|finance","自動化鎖帳：異常代幣流動與輸贏閾值自動鎖帳，禁人工單點盯盤|risk|tech","代理私下幣商監控：異常高頻贈點即凍結，條款明訂禁線下轉讓|risk|legal","禁玩家間轉贈代幣／公會分紅（商店審查紅線）|product|tech"]),
("F","金流","金流",["第一期是否收費定案（建議先不收費或只發測試點數）|boss|finance","App內點數販售走Apple IAP／Google Play Billing|finance|store","點數定價、效期、不可兌現標示清楚|finance|product","儲值入帳、補單、退款、chargeback流程|finance|csLead","發票開立與對帳流程（每日）|finance|admin","儲值上限與異常交易警示|finance|risk","金流商／商店抽成試算與毛利確認|finance|boss","客服查單權限最小化、不可自行承諾退費|csLead|cs","IAP串接＋儲值失敗補單＋每日對帳與退款演練|finance|csLead","送金幣綁定豆：不可轉移、設效期、不參與兌獎|product|tech","手動補幣雙簽：Howard＋建洲雙簽才可補發，防內部生幣|boss|finance","春節金流停擺緊急補點：日誌驗證先補點、對帳後補|finance|tech","單日玩家輸贏上限告警|risk|finance"]),
("G","客服人員的當責","值班",["客服當責者定版：欣燁（備援晉杰）|boss|csLead","值班表、服務時段、尖峰加人與遞補|csLead|cs","客訴分級P0–P3與SLA首回／結案時限|csLead|cs","補償／退費／解封授權額度表，超額上呈Howard|boss|csLead","FAQ與話術庫定版，不得自創承諾|csLead|cs","客服紅線簽收：不私加玩家、不代儲、不承諾兌現|csLead|cs","每日營運日報：客訴量、重大案件、異常帳號|csLead|ops","品質抽查與錯誤承諾糾正、回訓|csLead|cs","客服KPI：首回時間、結案時間、重開率、升級正確率|csLead|ops","客服單一渠道與公關應變SOP（禁回答變現問題）|csLead|cs","常見問題Chatbot上線，攔截重複案件|csLead|tech","試營運前兩週建洲進駐客服第二線支援|csLead|admin"]),
("H","教導鑫鬥陣伙伴","人與培訓",["T-14教材定版：操作手冊、FAQ話術、SOP、檢核表|partnerLead|product","T-10授課：定位紅線、產品與後台操作|tech|partnerLead","客服流程授課：分級、SLA、建單、升級|csLead|partner","T-7實機沙盒演練：斷線、結算爭議、儲值未入帳|csLead|partner","風控辨識演練：多帳號、故意輸分、異常儲值|risk|partner","個資與資安：帳密保管、資料不外流、保密簽署|legal|partner","T-3考核認證：筆試＋實機，由非本人判定|partnerLead|csLead","考核通過才給正式權限，權限清單逐人簽收|tech|partnerLead","未通過者只給測試帳號與補考安排|partnerLead|partner","T0陪跑與T+7回訓：依客訴案例修正教材|csLead|partner"]),
("I","試營運執行","值班",["封閉邀請名單與白名單分批放量計畫|ops|marketing","試營運公告：期間、清檔／點數保留、維護時段|ops|csLead","每日檢討會：穩定度、防弊、客訴、留存|ops|csLead","放量門檻：斷線率、配桌等待、重大Bug數|ops|tech","指標儀表板：D1／D7留存、配桌成功率、完成局數|product|tech","異常暫停與回滾決策人與判準|boss|ops","試營運結束條件：轉正式／延長／回滾|boss|ops","玩家回饋蒐集與版本修正排程|product|cs","1/29白名單封測200人：驗證金流與伺服器承載，春節後再放量回流|ops|csLead","1/29僅服務端熱更開服，不發新版App|tech|ops"]),
("J","舊歡樂城客戶名單：兩份分流","名單發送",["名單來源與原營運主體授權確認（未授權不抓）|boss|marketing","最小欄位抓取：不抓密碼、身分證、完整金流|tech|marketing","可發送名單判定：同意明確、未退訂、滿18、未停權、聯絡有效|marketing|csLead","待清理名單理由碼C01缺聯絡方式／C02重複|marketing|cs","待清理C03未滿18或年齡不明／C04停權異常|risk|cs","待清理C05已退訂（永久排除）／C06同意或授權不明|legal|marketing","待清理C07長期未登入分級處理|marketing|ops","清理後轉移：理由消除＋客服當責複核＋留紀錄|csLead|marketing","Send／No-Send閘門：試營運穩定、客服量能、退訂可用才首發|boss|csLead","分批發送、每日上限、退訂客訴超門檻即暫停|marketing|cs","舊名單個資來源法律意見書：合法受讓鏈確認，不合規名單銷毀|boss|legal","名單去識別化：真實個資放受控DB，檢核表只留ID與批次進度|tech|admin","名單清理與分派由建洲負責|admin|marketing"]),
("K","iOS／Android 雙平台上架","雙平台上架",["上架負責人定版：建洲（備援Howard）|boss|store","Apple Developer組織帳號核准|store|admin","Google Play開發者組織帳號核准與封閉測試要求|store|admin","模擬棋牌定位申報與年齡分級正確|store|legal","台灣遊戲分級登錄與警語|legal|store","隱私標籤（Apple）／Data safety（Google）與實際一致|store|tech","帳號刪除功能App內可完成|product|tech","商店文案、截圖、描述紅線核對|marketing|legal","TestFlight／Play封閉測試給內部與鑫鬥陣演練|store|partnerLead","送審時程預留退件修改，不壓試營運當週|store|ops","Store Release Gate：雙平台正式版核准才公開與大量發送|boss|store","強制更新、發布暫停、版本回退機制|tech|store","雙平台企業組織帳號核准（D-U-N-S＋棋牌上架合規審查）|store|admin","W2休閒包預審：TestFlight與Google內部測試先行|store|tech","雙平台提審W3（1/22前）通過，提審備註禁敏感字眼|store|legal"]),
("L","簽核與演練","值班",["Go／No-Go四方簽核：Howard、Howard、欣燁、建洲|boss|admin","演練S1斷線掉局與牌局恢復|tech|cs","演練S2結算爭議查核與回覆|risk|csLead","演練S3儲值未入帳補單|finance|cs","演練S4封號申訴與解封核准|risk|csLead","演練S5疑似串通通報升級|risk|partner","演練S6舊客戶要求停止接收／質疑資料來源|csLead|legal","演練S7商店退件修改與重新送審|store|tech"]),
("M","鑫鬥陣執行事項（8項）","人與培訓",["M1名片設計定版（美術小禎設計、欣燁溝通，QR只連官方管道）|ops|art","M1名片印製數量與發放紀錄|admin|partner","M2試營運企劃書（欣燁主軸、建洲送簽）|boss|ops","M2先送金幣機制：額度、條件、到期、防刷幣、不可兌現|product|partnerLead","M2留存量測：D1／D7、首局完成、回訪誘因|ops|marketing","M3原歡樂城玩家清單分批找回（試營運後）|marketing|partner","M3原歡樂城代理清單分開，合法推廣定義先定案|legal|partnerLead","M4詢問鑫鬥陣：地推工作清單（地點、人力、物料）|ops|partnerLead","M4地推排程、預算、KPI與紅線核准|boss|partner","M5數位行銷企劃案（欣燁主軸、建洲送簽）|boss|marketing","M5數位行銷企劃案，未簽核不投放|boss|admin","M6一般玩家排行榜規格（週／月榜、重置）|product|tech","M6排行榜隱私opt-out與防刷榜獎勵規則|risk|product","M7玩家溝通管道建站外（LINE社群／FB社團／Discord擇一）|csLead|partner","M7站外版規與管理員排班：站外不免責、禁私下交易招攬|csLead|cs","M8 App／Android儲值後開始玩：入帳確認→教學→快速配桌第一局|product|cs","排行榜去金幣化：只排勝局/成就，獎勵僅稱號頭像框|product|risk","代理改推廣員Affiliate：只算安裝固定費、簽防幣商切結|legal|partnerLead","站外開放社群首期禁止決策：只留1對1客服＋LINE OA單向公告|boss|csLead","美術素材驗收：修哥對接小禎點交（欣燁溝通）|qa|art"]),
("N","分工與備援","人與培訓",["欣燁6主責分工確認與備援安排|boss|ops","客服當責與執行分離複核（欣燁當責、晉杰執行）|csLead|cs","鑫鬥陣窗口與伙伴自核拆分（考核非本人判定）|partnerLead|csLead","建洲金流對帳與上架發布複核分離|finance|store","每角色備援人員填齊並完成交接清單|admin|ops","人員分工重切決策：欣燁拆分、晉杰客服當責、建洲備援評估|boss|ops"]),
]
questions = [
 ("Q1","客服當責者人選","欣燁（備援晉杰）"),("Q2","鑫鬥陣角色／人數／窗口","窗口欣燁（備援晉杰）；人數待填"),
 ("Q3","試營運起日（T0）","2027-01-29（五）建議，1月底前；正式上線2027-04-01"),("Q4","第一期是否收費／測試點數",""),("Q5","試營運企劃書交付日",""),
 ("Q6","先送金幣額度、效期與條件",""),("Q7","舊客戶名單來源位置與授權",""),("Q8","名單發送通道、每日上限、暫停門檻",""),
 ("Q9","上架地區與年齡政策",""),("Q10","App內是否販售點數與定價",""),("Q11","Apple／Google組織帳號與D-U-N-S現況",""),
 ("Q12","App形態與簽章保管方式",""),("Q13","地推地點、人力與預算",""),("Q14","數位行銷企劃案簽核時程",""),
 ("Q15","站外溝通管道選擇與管理員",""),("Q16","分工與備援人選定案",""),
 ("Q17","人員分工重切是否採納（晉杰客服當責等）",""),("Q18","站外開放社群首期是否禁止",""),
 ("Q19","臻禾後台登入帳號清單（每人一組帳密）","待填"),
]
items=[]; sections=[]
for sid,title,gate,arr in S:
    sections.append({"id":sid,"title":title,"gate":gate})
    for i,it in enumerate(arr,1):
        t,a,r=it.split("|"); items.append({"id":f"{sid}{i}","section":sid,"title":t,"a":a,"r":r})
data={"roles":[{"key":k,"label":l,"name":n,"backup":b} for k,l,n,b in roles],
      "sections":sections,"items":items,
      "questions":[{"id":q,"label":l,"preset":p} for q,l,p in questions]}
html = r"""<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>鑫鬥陣試營運當責平台</title>
<style>
:root{--bg:#fafafa;--card:#fff;--line:#e4e4e7;--txt:#09090b;--mut:#71717a;--acc:#18181b;--ok:#16a34a;--bad:#dc2626;--warn:#d97706;--soft:#f4f4f5;--radius:8px}
*{box-sizing:border-box}body{margin:0;font-family:Inter,"Noto Sans TC","PingFang TC","Microsoft JhengHei",system-ui,sans-serif;background:var(--bg);color:var(--txt);font-size:14px;line-height:1.5}
.topbar{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.topbar-in{max-width:1280px;margin:auto;display:flex;align-items:center;gap:12px;padding:10px 16px}
.company-logo{width:40px;height:40px;object-fit:contain;border:1px solid var(--line);border-radius:var(--radius);background:#fff}
.game-logo{width:36px;height:36px;object-fit:contain;border-radius:var(--radius);background:#fff}
h1{font-size:17px;font-weight:600;margin:0;letter-spacing:.02em}.sub{color:var(--mut);font-size:12px;margin:0}
.spacer{flex:1}.btn{background:var(--acc);color:#fff;border:1px solid var(--acc);border-radius:6px;padding:7px 12px;cursor:pointer;font-size:13px;font-weight:500}
.btn.ghost{background:#fff;color:var(--txt);border-color:var(--line)}.btn:hover{opacity:.85}
.layout{max-width:1120px;margin:auto;display:grid;grid-template-columns:232px 1fr;gap:16px;padding:16px;align-items:start}
aside{position:sticky;top:68px;display:flex;flex-direction:column;gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.card h2{font-size:12px;font-weight:600;letter-spacing:.08em;color:var(--mut);margin:0 0 10px}
.nav{display:flex;flex-direction:column;gap:2px}
.nav button{display:flex;justify-content:space-between;gap:8px;text-align:left;background:none;border:0;border-radius:6px;padding:7px 9px;cursor:pointer;font-size:13px;color:var(--txt)}
.nav button:hover{background:var(--soft)}.nav button.active{background:var(--acc);color:#fff}
.nav .cnt{color:var(--mut);font-size:12px}.nav button.active .cnt{color:#d4d4d8}
main{display:flex;flex-direction:column;gap:10px;min-width:0}
.gates{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:8px}
.gate{border:1px solid var(--line);border-radius:var(--radius);padding:10px}
.gate b{font-size:13px}.dot{width:8px;height:8px;border-radius:50%;display:inline-block;background:var(--warn);margin-right:6px}
.gate.go .dot{background:var(--ok)}.gate.no .dot{background:var(--bad)}
.meta{color:var(--mut);font-size:12px}
.bar{height:6px;background:var(--soft);border-radius:99px;overflow:hidden;margin:8px 0}.bar i{display:block;height:100%;background:var(--acc)}
.people{display:grid;grid-template-columns:repeat(auto-fill,minmax(168px,1fr));gap:8px}
.person{border:1px solid var(--line);border-radius:var(--radius);padding:10px}
.person b{font-size:13px}.badge{display:inline-flex;align-items:center;border:1px solid var(--line);border-radius:99px;padding:1px 8px;font-size:11px;font-weight:500;background:#fff;margin:2px 2px 0 0}
.badge.dark{background:var(--acc);color:#fff;border-color:var(--acc)}
.personBtn{margin-top:8px;width:100%;background:#fff;border:1px solid var(--line);border-radius:6px;padding:5px;cursor:pointer;font-size:12px}
.personBtn.active{background:var(--acc);color:#fff}
.toolbar{position:sticky;top:61px;z-index:10;background:var(--bg);padding:8px 0;display:flex;flex-wrap:wrap;gap:8px}
input,select,textarea{background:#fff;color:var(--txt);border:1px solid var(--line);border-radius:6px;padding:7px 10px;font-size:13px;font-family:inherit}
input:focus,select:focus{outline:2px solid #a1a1aa;outline-offset:0}
#filterStatus{display:none;align-items:center;gap:10px;flex-wrap:wrap;background:var(--soft);border:1px solid var(--line);border-radius:var(--radius);padding:9px 12px;scroll-margin-top:120px}
#filterStatus.show{display:flex}
.sec-head{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.sec-head .bar{flex:1;min-width:120px}
.item{border-top:1px solid var(--line);padding:5px 2px;font-size:13px}
body.present{font-size:125%}body.present .toolbar,body.present aside,body.present #sheetTabs{display:none!important}
.kpibar{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.kpi{border:1px solid var(--line);border-radius:8px;padding:6px 12px;background:#fff}.kpi b{font-size:15px}
.item.done .t{color:var(--mut);text-decoration:line-through}
.item .row{display:flex;gap:10px;align-items:flex-start}
.item input[type=checkbox]{width:16px;height:16px;margin-top:2px;accent-color:var(--acc)}
.t{font-weight:500}.id{color:var(--mut);font-size:12px;font-weight:600;margin-right:6px}
details{margin:6px 0 0 26px}summary{cursor:pointer;color:var(--mut);font-size:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:8px;margin-top:8px}
label{font-size:12px;color:var(--mut);display:flex;flex-direction:column;gap:4px}
.req{color:var(--bad)}
input.invalid{border-color:var(--bad);outline:2px solid #fecaca}
.planMsg{color:var(--bad);font-size:12px;margin-top:6px;display:none}.planMsg.show{display:block}
.empty{border:1px dashed var(--line);border-radius:12px;padding:28px;text-align:center;color:var(--mut);background:#fff}
.redline{border-left:3px solid var(--bad)}.redline ul{margin:0;padding-left:18px;color:#3f3f46}
details.card summary{font-size:14px;font-weight:600;color:var(--txt)}
@media(max-width:1024px){.wrap{padding:12px}.gates{grid-template-columns:repeat(auto-fit,minmax(130px,1fr))}}
@media(max-width:860px){.layout{grid-template-columns:1fr}aside{position:static}.nav{flex-direction:row;flex-wrap:wrap}.toolbar{top:57px}.sub{display:none}table{font-size:13px}button,input,select{min-height:40px}}
@media(max-width:480px){body{font-size:15px}.card{padding:12px}h1{font-size:19px}#sheetTabs button{font-size:13px;padding:10px 4px}.gates{grid-template-columns:1fr 1fr}}
</style>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/frappe-gantt/dist/frappe-gantt.css">
<script src="https://cdn.jsdelivr.net/npm/frappe-gantt/dist/frappe-gantt.umd.js"></script>
</head><body>
<header class="topbar"><div class="topbar-in">
<img class="company-logo" alt="HZ 公司 Logo" src="__HZ__" title="回首頁" style="cursor:pointer" onclick="showSheet('wbs')">
<img class="game-logo" alt="鬥陣聯盟 遊戲 Logo" src="__GAME__">
<div><h1>鑫鬥陣試營運當責平台</h1><p class="sub">棋牌線上平台試營運檢核表・誰當責、誰執行、誰備援</p></div>
<div class="spacer"></div><span id="overall" class="badge dark"></span><button class="btn" id="loginBtn" onclick="openLogin()">登入</button><button class="btn ghost" onclick="doLogout()">登出</button>
</div></header>
<div id="loginScreen" style="display:none;position:fixed;inset:0;z-index:50;background:var(--bg);align-items:center;justify-content:center;padding:16px">
<div class="card" style="width:min(400px,100%);text-align:center;padding:28px">
<img class="company-logo" alt="HZ 公司 Logo" src="__HZ__" style="width:56px;height:56px">
<div style="display:flex;justify-content:center;align-items:center;gap:10px;margin-top:12px"><img class="game-logo" alt="鬥陣聯盟 遊戲 Logo" src="__GAME__"><h1>鑫鬥陣試營運當責平台</h1></div>
<p class="meta" style="margin:10px 0 18px">臻禾・鑫鬥陣<br>請輸入帳號與密碼登入</p>
<label style="text-align:left">帳號<input id="loginEmail" type="text" autocomplete="username" placeholder="請輸入帳號"></label>
<label style="text-align:left;margin-top:10px">密碼<input id="loginPwd" type="password" autocomplete="current-password" placeholder="請輸入密碼" style="width:100%"></label>
<div id="loginMsg" class="planMsg"></div>
<button class="btn" style="width:100%;margin-top:14px;padding:10px" onclick="doLogin()">登入</button>
<p class="meta" style="margin-top:14px">強制 MFA 兩步驟驗證・依角色群組 RBAC・登入稽核 log<br>正式環境串接 Google Workspace SSO 後啟用</p>
</div></div>
<div class="layout">
<aside>
<section class="card"><h2>章節</h2><nav class="nav" id="sideNav"></nav></section>
</aside>
<main>
<section class="card" style="padding:8px 12px"><div class="kpibar">
<span class="kpi">試營運 <b>2027-01-29</b> <span id="cdTrial">—</span></span>
<span class="kpi">正式上線 <b>2027-04-01</b> <span id="cdLaunch">—</span></span>
</div></section>
<nav id="sheetTabs" style="display:flex;gap:4px;flex-wrap:wrap;background:var(--soft);border:1px solid var(--line);border-radius:10px;padding:4px">
<button data-tab="war" onclick="showSheet('war')">戰情室</button>
<button data-tab="wbs" onclick="showSheet('wbs')">WBS</button>
<button data-tab="checklist" onclick="showSheet('checklist')">當責檢核表</button>
<button data-tab="gov" onclick="showSheet('gov')">治理與簽核</button>
</nav>
<style>#sheetTabs button{flex:1;border:0;background:transparent;border-radius:7px;padding:8px 12px;cursor:pointer;font-size:14px;font-weight:500;color:var(--mut)}#sheetTabs button.active{background:#fff;color:var(--txt);box-shadow:0 1px 3px rgba(0,0,0,.12)}</style>
<section class="card" data-sheet="war"><h2>全案健康度</h2><div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><span id="healthLight" style="font-size:28px">🟡</span><span id="healthText" style="font-size:15px">黃燈：決策與帳號送件進行中</span><span class="meta" id="healthMeta"></span></div></section>
<section class="card" data-sheet="war"><h2>里程碑</h2><div class="gates">
<div class="gate"><b>M0 決策凍結</b><br><span class="meta">01-07</span></div>
<div class="gate"><b>M1 法遵帳號</b><br><span class="meta">01-15</span></div>
<div class="gate"><b>M2 產品凍結</b><br><span class="meta">01-22</span></div>
<div class="gate"><b>M3 培訓考核</b><br><span class="meta">01-28</span></div>
<div class="gate"><b>T0 試營運封測</b><br><span class="meta">01-29</span></div>
<div class="gate"><b>正式上線</b><br><span class="meta">04-01</span></div></div></section>
<section class="card" data-sheet="war"><h2>我的工作（由近到遠）</h2><div id="myWork" class="meta">—</div></section>
<section class="card" data-sheet="war"><h2>紅色卡點（前 3）</h2><div id="warBlockers" class="meta">—</div></section>
<section class="card" data-sheet="war"><h2>本週交付</h2><div class="meta" style="line-height:2">01-07 Q1–Q19 決策定案（Howard）<br>01-08 試營運企劃書送簽（欣燁主軸、建洲送簽）<br>01-08 Apple／Google 組織帳號送件（建洲）</div></section>
<section class="card" data-sheet="war"><h2>Go／No-Go 閘門</h2><div id="warGates" class="gates"></div></section>
<section class="card" data-sheet="wbs"><h2>卡點清單</h2><div id="blockers" class="meta">—</div></section>
<section class="card" data-sheet="wbs"><h2>時程與里程碑</h2>
<p class="meta">基準：2027 年 1 月底前開始試營運（建議 T0 = 2027-01-29 週五，避開 01-31 週日）、2027-04-01 正式上線。</p>
<div class="gates">
<div class="gate"><b>M0 決策凍結</b><br><span class="meta">2027-01-07</span></div>
<div class="gate"><b>M1 法遵帳號</b><br><span class="meta">2027-01-15</span></div>
<div class="gate"><b>M2 產品凍結</b><br><span class="meta">2027-01-22</span></div>
<div class="gate"><b>M3 培訓考核</b><br><span class="meta">2027-01-28</span></div>
<div class="gate"><b>M4 試營運 T0</b><br><span class="meta">2027-01-29</span></div>
<div class="gate"><b>M5 試營運穩定</b><br><span class="meta">2027-02-28</span></div>
<div class="gate"><b>M6 名單發送</b><br><span class="meta">2027-03-01 起</span></div>
<div class="gate"><b>M7 雙平台核准</b><br><span class="meta">2027-03-25</span></div>
<div class="gate"><b>M8 正式上線</b><br><span class="meta">2027-04-01</span></div>
<div class="gate"><b>M9 陪跑結束</b><br><span class="meta">2027-04-14</span></div>
</div></section>
<section class="card" data-sheet="wbs"><h2>WBS 時間表（Frappe Gantt）</h2>
<div style="display:flex;gap:6px;margin-bottom:8px"><button class="btn ghost" onclick="ganttView('Day')">日</button><button class="btn ghost" onclick="ganttView('Week')">週</button><button class="btn ghost" onclick="ganttView('Month')">月</button></div>
<div style="overflow:auto;max-height:70vh;border:1px solid var(--line);border-radius:8px"><svg id="frappeGantt"></svg></div>
<p class="meta">例假日已排除：元旦 1/1、春節 2/4–2/10、228 補假 3/1、清明 4/5–4/6、每週六日。試營運 1/29、正式上線 4/1。</p></section>
<section class="card" data-sheet="wbs"><h2>全部 WBS</h2><div style="overflow-x:auto">__WBS_TABLE__</div></section>
<section class="card" data-sheet="wbs"><h2>個人 WBS</h2>__WBS_PERSONAL__</section>
<section class="card" data-sheet="wbs"><h2>Go／No-Go 閘門</h2><div id="gates" class="gates"></div></section>
<section class="card" data-sheet="gov"><h2>帳號權限階層</h2><div class="meta" style="line-height:2">
<b>最高權限：盛欣（我司）</b> — 平台最高權限擁有者，管理鑫鬥陣站長管理員 admin 本身（開通／停用／權限調整／稽核），鑫鬥陣無法變更或移除盛欣帳號。<br>
<b>次者：鑫鬥陣站長管理員 admin</b> — 管理全部營運帳號與日常後台作業，但受盛欣最高權限帳號管理與稽核。<br>
一般帳號 — 依角色最小權限，由站長管理員 admin 開通，盛欣可稽核與停用。
</div></section>
<section class="card" data-sheet="gov"><h2>人員切分</h2><div id="people" class="people"></div></section>
<div class="toolbar" data-sheet="checklist">
<input id="q" type="search" placeholder="搜尋檢核項目…" style="flex:2;min-width:170px">
<select id="fPerson"><option value="">依人員（全部）</option></select>
<select id="fStatus"><option value="">全部狀態</option><option value="todo">未開始</option><option value="doing">進行中</option><option value="done">完成</option><option value="blocked">阻塞</option><option value="na">不適用</option></select>
<select id="fSection"><option value="">全部章節</option></select>
<button class="btn" id="copyBtn">複製摘要</button><button class="btn ghost" id="dlBtn">下載 JSON</button><button class="btn ghost" id="resetBtn">重置</button>
</div>
<div id="filterStatus" role="status" data-sheet="checklist"></div>
<div id="sections" data-sheet="checklist"></div>
<section class="card" data-sheet="gov"><h2>待確認 Q1–Q19</h2><div id="questions" class="grid"></div></section>
<section class="card" data-sheet="gov"><h2>修改紀錄</h2><div id="modLog" class="meta">尚無修改紀錄（日期與規劃時間已由專家預填，各負責人可直接修改，修改會記錄在此）</div></section>
<section class="card" data-sheet="gov"><h2>簽核</h2><div class="grid" id="signs"></div></section>
<p class="meta">內部文件，含人員姓名；進度保存在此瀏覽器 localStorage。負責人第一次填寫每項時，必須填目標日期與規劃時間，才能標記進行中／完成；勾選完成前請填驗收證據。</p>
</main></div>
<script>
const DATA=__DATA__;
const KEY="xindouzhen-trial-checklist-v1";
let state={};try{state=JSON.parse(localStorage.getItem(KEY)||"{}");}catch(e){state={};}
state.items=state.items||{}; state.answers=state.answers||{}; state.log=state.log||[];
const PLAN={A:["2027-01-15","1/5–1/15，法遵定版"],B:["2027-01-15","1/5–1/15，帳號申請並行"],C:["2027-01-22","1/12–1/22，凍結前每日站會"],D:["2027-01-22","1/12–1/22，壓測排 1/20–1/22"],E:["2027-01-24","1/15–1/24，規則定版後演練"],F:["2027-01-24","1/15–1/24，沙盒先行"],G:["2027-01-24","1/15–1/24，話術定版＋排班"],H:["2027-01-28","1/15 培訓、1/22 演練、1/26 考核"],I:["2027-01-29","1/29 T0 上線，首週每日戰情會"],J:["2027-03-01","2 月清理、3/1 起分批發送"],K:["2027-03-25","2 月送審、預留退件修改 2 週"],L:["2027-01-28","1/26–1/28 演練＋四方簽核"],M:["2027-01-20","企劃書 1/10、行銷案 1/15 簽核"],N:["2027-01-24","1/20 前指定備援並交接"],O:["2027-01-15","1/8–1/15 決策定案"]};
DATA.items.forEach(i=>{const cur=state.items[i.id]||{};const pl=PLAN[i.section];
 if(pl&&!cur.due&&!cur.planned){state.items[i.id]={status:"todo",owner:"",evidence:"",...cur,due:pl[0],planned:pl[1],prefilled:"專家預填 2026-12-31"};}});
const role=k=>DATA.roles.find(r=>r.key===k);
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(state));}catch(e){alert("進度儲存失敗（瀏覽器儲存空間不足或被封鎖）");}};
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
document.getElementById("people").innerHTML=DATA.roles.map(r=>`<div class="person"><b>${esc(r.label)}</b><br>${esc(r.name)} <span class="meta">備援 ${esc(r.backup)}</span><br><span class="badge">A ${DATA.items.filter(i=>i.a===r.key).length}</span><span class="badge">R ${DATA.items.filter(i=>i.r===r.key).length}</span>
<button class="personBtn" data-person="${esc(r.name)}">只看此人</button></div>`).join("");
document.querySelectorAll(".personBtn").forEach(b=>b.addEventListener("click",()=>filterPerson(b.dataset.person)));
const fp=document.getElementById("fPerson");
[...new Set(DATA.roles.map(r=>r.name))].forEach(n=>fp.innerHTML+=`<option>${esc(n)}</option>`);
const fs=document.getElementById("fSection");
DATA.sections.forEach(s=>fs.innerHTML+=`<option value="${s.id}">${s.id}. ${esc(s.title)}</option>`);
function itemState(id){return state.items[id]||{status:"todo",owner:"",evidence:"",due:"",planned:""};}
function renderNav(){
 const sec=fs.value;
 document.getElementById("sideNav").innerHTML=
 `<button data-sec="" class="${!sec?"active":""}"><span>全部章節</span><span class="cnt">${DATA.items.filter(i=>["done","na"].includes(itemState(i.id).status)).length}／${DATA.items.length}</span></button>`+
 DATA.sections.map(s=>{const all=DATA.items.filter(i=>i.section===s.id);
  const done=all.filter(i=>["done","na"].includes(itemState(i.id).status)).length;
  const owners=[...new Set(all.map(i=>role(i.a).name))].join("、");
  return `<button data-sec="${s.id}" class="${sec===s.id?"active":""}"><span>${s.id}. ${esc(s.title)}<br><small style="opacity:.65">負責人：${owners}</small></span><span class="cnt">${done}／${all.length}</span></button>`;}).join("");
 document.querySelectorAll("#sideNav button").forEach(b=>b.onclick=()=>{fs.value=b.dataset.sec;render();
  document.getElementById("filterStatus").scrollIntoView({behavior:"smooth",block:"start"});});
}
function filterPerson(n){
  const target=(fp.value===n)?"":n;
  document.getElementById("q").value="";document.getElementById("fStatus").value="";fs.value="";
  fp.value=target;render();showSheet("checklist");document.getElementById("filterStatus").scrollIntoView({behavior:"smooth",block:"start"});
  document.getElementById("filterStatus").scrollIntoView({behavior:"smooth",block:"start"});
}
function clearFilters(){
  document.getElementById("q").value="";document.getElementById("fStatus").value="";fs.value="";fp.value="";
  render();document.getElementById("filterStatus").scrollIntoView({behavior:"smooth",block:"start"});
}
function render(){
 const q=document.getElementById("q").value.trim(),person=fp.value,st=document.getElementById("fStatus").value,sec=fs.value;
 document.getElementById("sections").innerHTML=DATA.sections.map(s=>{
  const all=DATA.items.filter(i=>i.section===s.id);
  const done=all.filter(i=>["done","na"].includes(itemState(i.id).status)).length;
  const pct=all.length?Math.round(done/all.length*100):0;
  const shown=all.filter(i=>{
    const v=itemState(i.id);
    return (!sec||sec===s.id)&&(!st||v.status===st)&&(!person||role(i.a).name===person||role(i.r).name===person)
      &&(!q||(i.id+i.title+role(i.a).label+role(i.r).label).includes(q));});
  if(!shown.length)return"";
  return `<section class="card" style="margin-bottom:12px"><div class="sec-head"><h2 style="margin:0">${s.id}. ${esc(s.title)}</h2><span class="badge">${esc(s.gate)}</span><div class="bar"><i style="width:${pct}%"></i></div><span class="meta">${done}／${all.length}（${pct}%）</span></div>`+
  shown.map(i=>{const v=itemState(i.id);return `<div class="item ${v.status==="done"?"done":""}" data-item="${i.id}">
   <div class="row"><input type="checkbox" ${v.status==="done"?"checked":""} onchange="setItem('${i.id}','status',this.checked?'done':'todo')">
   <div><span class="id">${i.id}</span><span class="t">${esc(i.title)}</span>
   <div class="meta">當責 ${esc(role(i.a).name)}・截止 ${esc(v.due||"未填")}</div></div></div>
   <details><summary>詳情 ›</summary><div class="meta" style="margin:6px 0">說明：${esc(i.title)}。當責 ${esc(role(i.a).name)}，執行 ${esc(role(i.r).name)}，截止 ${esc(v.due||"未填")}，完成後填證據驗收。</div>
   <div class="grid">
    <label>狀態<select onchange="setItem('${i.id}','status',this.value)">
     ${[["todo","未開始"],["doing","進行中"],["done","完成"],["blocked","阻塞"],["na","不適用"]].map(([x,t])=>`<option value="${x}" ${v.status===x?"selected":""}>${t}</option>`).join("")}</select></label>
    <label>負責人姓名<input class="f-owner" value="${esc(v.owner)}" placeholder="${esc(role(i.r).name)}" oninput="saveField('${i.id}','owner',this.value)" onchange="checkPlan('${i.id}',true)"></label>
    <label>目標日期 <span class="req">＊必填</span><input class="f-due" type="date" value="${esc(v.due)}" oninput="saveField('${i.id}','due',this.value);this.classList.remove('invalid')"></label>
    <label>規劃時間 <span class="req">＊必填</span><input class="f-planned" value="${esc(v.planned||"")}" placeholder="例：4 小時／3 天" oninput="saveField('${i.id}','planned',this.value);this.classList.remove('invalid')"></label>
    <label>驗收證據<input value="${esc(v.evidence)}" placeholder="文件／連結／紀錄" oninput="saveField('${i.id}','evidence',this.value)"></label>
   </div><div class="planMsg">負責人第一次填寫時，必須填「目標日期」與「規劃時間」，填好才能標記進行中／完成。</div></details></div>`;}).join("")+"</section>";}).join("");
 const shownCount=document.querySelectorAll("#sections .item").length;
 if(!shownCount)document.getElementById("sections").innerHTML='<div class="empty">目前篩選條件下沒有項目。請清除篩選或調整搜尋。</div>';
 const stEl=document.getElementById("fStatus"),secName=sec?DATA.sections.find(s=>s.id===sec).title:"";
 const parts=[];if(person)parts.push(`只看 <b>${esc(person)}</b>（A 當責或 R 執行）`);
 if(q)parts.push(`搜尋「${esc(q)}」`);if(st)parts.push(`狀態：${esc(stEl.options[stEl.selectedIndex].text)}`);
 if(sec)parts.push(`章節：${esc(sec)}. ${esc(secName)}`);
 const box=document.getElementById("filterStatus");
 box.className=parts.length?"show":"";box.id="filterStatus";
 box.innerHTML=parts.length?`<span>目前篩選：${parts.join("・")}，共顯示 <b>${shownCount}</b>／${DATA.items.length} 項</span><button class="btn ghost" onclick="clearFilters()">清除篩選，顯示全部 ${DATA.items.length} 項</button>`:"";
 document.querySelectorAll(".personBtn").forEach(b=>{
   const on=person&&b.dataset.person===person;b.classList.toggle("active",!!on);
   b.textContent=on?"取消只看此人":"只看此人";b.setAttribute("aria-pressed",on?"true":"false");});
 renderGates();renderNav();
}
function renderLog(){const el=document.getElementById("modLog");if(!el)return;
 el.innerHTML=state.log.length?state.log.slice(0,50).map(l=>`<div>${l.at.slice(0,16).replace("T"," ")}・${esc(l.by)}・${esc(l.item)} ${esc(l.field)}：${esc(l.from)||"（空）"} → ${esc(l.to)||"（空）"}</div>`).join(""):"尚無修改紀錄（日期與規劃時間已由專家預填，各負責人可直接修改，修改會記錄在此）";}
function renderGates(){
 const gates=[...new Set(DATA.sections.map(s=>s.gate))];
 document.getElementById("gates").innerHTML=gates.map(g=>{
  const its=DATA.items.filter(i=>DATA.sections.find(s=>s.id===i.section).gate===g);
  const blocked=its.some(i=>itemState(i.id).status==="blocked");
  const done=its.filter(i=>["done","na"].includes(itemState(i.id).status)).length;
  const cls=blocked?"no":done===its.length?"go":"";
  const txt=blocked?"NO-GO 阻塞":done===its.length?"GO":"尚未達 Go";
  return `<div class="gate ${cls}"><span class="dot"></span><b>${esc(g)}</b><br><span class="meta">${txt}・${done}／${its.length}</span></div>`;}).join("");
 const total=DATA.items.length,done=DATA.items.filter(i=>["done","na"].includes(itemState(i.id).status)).length;
 const blk=DATA.items.filter(i=>itemState(i.id).status==="blocked");
const qLeft=DATA.questions.filter(q=>!(state.answers&&state.answers[q.id])).length;
{const u=state.answers.loginUser||"";const mine=DATA.items.filter(i=>u&&(role(i.a).name===u||role(i.r).name===u||u.toLowerCase()===role(i.a).name.toLowerCase())).map(i=>({i,v:itemState(i.id)})).filter(x=>!["done","na"].includes(x.v.status)).sort((a,b)=>(a.v.due||"9999").localeCompare(b.v.due||"9999"));
 document.getElementById("myWork").innerHTML=mine.length?mine.slice(0,15).map(x=>`<div>${esc(x.v.due||"未填")}・${x.i.id} ${esc(x.i.title)}（當責 ${esc(role(x.i.a).name)}）</div>`).join(""):"登入帳號與負責人姓名相同時，這裡列出你的工作（由近到遠）。";}
 document.getElementById("warBlockers").innerHTML=(blk.length?blk.slice(0,3).map(i=>`<div style="color:var(--bad)">● ${i.id} ${esc(i.title)}（A ${esc(role(i.a).name)}）</div>`).join(""):"目前無阻塞項目")+"<div style='margin-top:6px'>待確認未答：<b>"+qLeft+"</b>／"+DATA.questions.length+"</div>";
 document.getElementById("warGates").innerHTML=document.getElementById("gates").innerHTML;
 document.getElementById("blockers").innerHTML=(blk.length?blk.map(i=>`<div style="color:var(--bad)">● ${i.id} ${esc(i.title)}（A ${esc(role(i.a).name)}）</div>`).join(""):"目前無阻塞項目")+"<div style='margin-top:6px'>待確認未答：<b>"+qLeft+"</b>／"+DATA.questions.length+"（見治理與簽核）</div>";
document.getElementById("overall").textContent=`總進度 ${done}／${total}（${Math.round(done/total*100)}%）`;
}
function saveField(id,k,v){const old=itemState(id)[k]||"";if(old===v)return;
 state.items[id]={...itemState(id),[k]:v,lastBy:state.answers.loginUser||"未登入",lastAt:new Date().toISOString()};
 state.log.unshift({at:new Date().toISOString(),by:state.answers.loginUser||"未登入",item:id,field:k,from:String(old).slice(0,60),to:String(v).slice(0,60)});
 state.log=state.log.slice(0,500);save();renderLog();}
function checkPlan(id,fromOwner){
  const v=itemState(id),missing=[];
  if(!v.due)missing.push("目標日期");if(!(v.planned||"").trim())missing.push("規劃時間");
  if(!missing.length)return true;
  if(fromOwner&&!(v.owner||"").trim())return true;
  render();
  const box=document.querySelector(`[data-item="${id}"]`);
  if(box){box.querySelector("details").open=true;
    if(!v.due)box.querySelector(".f-due").classList.add("invalid");
    if(!(v.planned||"").trim())box.querySelector(".f-planned").classList.add("invalid");
    box.querySelector(".planMsg").classList.add("show");
    box.scrollIntoView({behavior:"smooth",block:"center"});}
  alert(`${id} 尚未填「${missing.join("」與「")}」。\n負責人第一次填寫時必須填目標日期與規劃時間，填好才能標記進行中／完成。`);
  return false;
}
function setItem(id,k,v){
  if(k==="status"&&(v==="doing"||v==="done")&&!checkPlan(id,false))return;
  state.items[id]={...itemState(id),[k]:v};save();render();
}
["q","fPerson","fStatus","fSection"].forEach(id=>{const el=document.getElementById(id);
  el.addEventListener("input",render);el.addEventListener("change",render);});
document.getElementById("questions").innerHTML=DATA.questions.map(x=>
 `<label>${x.id} ${esc(x.label)}<input value="${esc(state.answers[x.id]??x.preset)}" oninput="state.answers['${x.id}']=this.value;save()"></label>`).join("");
document.getElementById("signs").innerHTML=["Howard（數位行銷簽核）","Howard（法遵）","欣燁（營運／客服當責）","建洲（金流／上架）"].map((n,i)=>
 `<label>${n}<input placeholder="簽名／日期" value="${esc(state.answers["sign"+i]||"")}" oninput="state.answers['sign${i}']=this.value;save()"></label>`).join("");
function summary(){
 const lines=["鑫鬥陣試營運當責平台｜進度摘要"];
 DATA.sections.forEach(s=>{const a=DATA.items.filter(i=>i.section===s.id);
  lines.push(`${s.id}. ${s.title}：${a.filter(i=>["done","na"].includes(itemState(i.id).status)).length}／${a.length}`);});
 DATA.questions.forEach(x=>lines.push(`${x.id} ${x.label}：${state.answers[x.id]??x.preset??""}`));
 const planned=DATA.items.filter(i=>{const v=itemState(i.id);
   return v.status!=="todo"||v.owner||v.due||v.planned||v.evidence;});
 if(planned.length){lines.push("","項目規劃（負責人／目標日期／規劃時間／狀態）：");
  const stTxt={todo:"未開始",doing:"進行中",done:"完成",blocked:"阻塞",na:"不適用"};
  planned.forEach(i=>{const v=itemState(i.id);
   lines.push(`${i.id} ${i.title}｜負責人：${v.owner||role(i.r).name}｜目標日期：${v.due||"未填"}｜規劃時間：${v.planned||"未填"}｜狀態：${stTxt[v.status]}${v.evidence?"｜證據："+v.evidence:""}`);});}
 return lines.join("\n");}
document.getElementById("copyBtn").onclick=async()=>{
 const txt=summary();
 try{await navigator.clipboard.writeText(txt);}
 catch(e){const t=document.createElement("textarea");t.value=txt;document.body.appendChild(t);
   t.select();document.execCommand("copy");t.remove();}
 alert("已複製進度摘要（含目標日期與規劃時間）");};
document.getElementById("dlBtn").onclick=()=>{const a=document.createElement("a");
 const url=URL.createObjectURL(new Blob([JSON.stringify({summary:summary(),state},null,2)],{type:"application/json"}));
 a.href=url;a.download="xindouzhen-checklist-progress.json";document.body.appendChild(a);a.click();
 a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);};
document.getElementById("resetBtn").onclick=()=>{if(confirm("確定重置全部進度？")){state={items:{},answers:{}};save();location.reload();}};
const HOLIDAYS=new Set(["2027-01-01","2027-02-04","2027-02-05","2027-02-08","2027-02-09","2027-02-10","2027-03-01","2027-04-05","2027-04-06"]);
function workdaysTo(date){const t=new Date(date+"T00:00:00+08:00");let d=new Date();d=new Date(d.getFullYear(),d.getMonth(),d.getDate());let n=0;
 while(d<t){d.setDate(d.getDate()+1);const wd=d.getDay();const key=d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0");
  if(wd!==0&&wd!==6&&!HOLIDAYS.has(key))n++;}return n;}
function countdown(id,date){const el=document.getElementById(id);if(!el)return;
 const tick=()=>{const n=workdaysTo(date);const now=new Date();const end=new Date(now.getFullYear(),now.getMonth(),now.getDate()+1);
  let r=Math.max(0,Math.floor((end-now)/1000));const h=String(Math.floor(r/3600)).padStart(2,"0"),m=String(Math.floor(r%3600/60)).padStart(2,"0"),sec=String(r%60).padStart(2,"0");
  el.textContent=n>0?`倒數 ${n} 個工作天 ${h}:${m}:${sec}`:"就是今天";};
 tick();setInterval(tick,1000);}
countdown("cdTrial","2027-01-29");countdown("cdLaunch","2027-04-01");
let frappeGantt=null;
const EXPLAIN={t4_5:"送給玩家的金幣綁定帳號、不能轉手，防多帳號洗幣與私下賣幣；排行榜只比勝場/成就、不比金幣，獎勵稱號/頭像框。目的：金幣不能買賣，平台是娛樂不是賭博。"};
function initGantt(){if(frappeGantt||typeof Gantt==="undefined")return;
 frappeGantt=new Gantt("#frappeGantt",__GANTT_TASKS__,{view_mode:"Month",language:"zh",bar_height:18,padding:10,column_width:90,
  custom_popup_html:t=>`<div style="padding:8px 10px;font-size:13px;max-width:320px"><b>${t.name}</b><br>${t._start.toISOString().slice(0,10)} – ${t._end.toISOString().slice(0,10)}<br><span style="color:#555">${EXPLAIN[t.id]||"點開檢核表對應項目看說明與驗收證據。"}</span></div>`});}
function ganttView(m){initGantt();if(frappeGantt)frappeGantt.change_view_mode(m);}

function openLogin(){document.getElementById("loginScreen").style.display="flex";}
function closeLogin(){document.getElementById("loginScreen").style.display="none";}
function doLogin(){let v=document.getElementById("loginEmail").value.trim();
 const msg=document.getElementById("loginMsg");
 const pwd=document.getElementById("loginPwd").value;
 if(!pwd){msg.textContent="請輸入密碼。";msg.classList.add("show");return;}
 document.getElementById("loginPwd").value="";
 msg.classList.remove("show");
 state.answers.loginUser=v;save();updateLoginBtn();closeLogin();initWbsEdit();
 alert("已以 "+v+" 登入（示範畫面；正式環境將串接 Google Workspace SSO＋MFA）。");}
function updateLoginBtn(){const u=state.answers.loginUser;
 document.getElementById("loginBtn").textContent=u?("已登入："+u):"登入";}
updateLoginBtn();
if(!state.answers.loginUser){document.getElementById("loginScreen").style.display="flex";}else{initWbsEdit();}
function ownerMatch(a){const u=(state.answers.loginUser||"").toLowerCase();return a.toLowerCase()===u||a.includes(state.answers.loginUser||"\0");}
function initWbsEdit(){document.querySelectorAll('[data-sheet="wbs"] table tr').forEach(tr=>{const td=tr.querySelectorAll("td");if(td.length<8)return;
 const a=td[2].textContent.trim();if(!ownerMatch(a))return;
 [4,5].forEach(i=>{const old=td[i].textContent.trim();const inp=document.createElement("input");inp.type="date";inp.value="2027-"+old;inp.style.cssText="border:1px solid var(--line);border-radius:6px;padding:2px 4px;font-size:12px";
  inp.onchange=()=>{const nv=inp.value.slice(5);state.log.unshift({at:new Date().toISOString(),by:state.answers.loginUser,item:td[0].textContent.trim()+" "+td[1].textContent.trim(),field:i===4?"起日":"訖日",from:old,to:nv});save();renderLog();alert("已修改並記錄："+old+" → "+nv);};
  td[i].textContent="";td[i].appendChild(inp);});});}
function doLogout(){delete state.answers.loginUser;save();updateLoginBtn();document.getElementById("loginScreen").style.display="flex";}

let wbsFont=14;function wbsZoom(d){wbsFont=Math.min(20,Math.max(12,wbsFont+d));document.querySelectorAll('[data-sheet="wbs"] table,[data-sheet="wbs"] td,[data-sheet="wbs"] th').forEach(e=>e.style.fontSize=wbsFont+"px");}
let ganttW=1600;function ganttZoom(d){ganttW=Math.min(4000,Math.max(900,ganttW+d));const g=document.getElementById('gantt');if(g)g.style.minWidth=ganttW+'px';}
function showSheet(name){if(name==="wbs")setTimeout(initGantt,50);
 document.querySelectorAll("[data-sheet]").forEach(el=>{el.style.display=el.dataset.sheet===name?"":"none";});
 document.querySelectorAll("#sheetTabs button").forEach(b=>b.classList.toggle("active",b.dataset.tab===name));
 document.querySelector("aside").style.display=name==="checklist"?"":"none";
 document.querySelector(".layout").style.gridTemplateColumns=name==="checklist"?"":"1fr";
 window.scrollTo({top:0,behavior:"smooth"});
}
showSheet("war");renderLog();
render();
</script></body></html>
"""
html=html.replace("__GAME__",b64("assets/game-logo-douzhen-lianmeng.png"))
html=html.replace("__HZ__",b64("assets/company-logo-hz.png"))
wbs=(root/"WBS.md").read_text()
rows=[l for l in wbs.splitlines() if l.startswith("| ") and "---" not in l]
def tbl(rs):
    out=['<table style="border-collapse:collapse;font-size:12px;min-width:640px">']
    for i,r in enumerate(rs):
        cells=[c.strip() for c in r.strip("|").split("|")]
        tag="th" if i==0 else "td"
        out.append("<tr>"+"".join(f'<{tag} style="border:1px solid var(--line);padding:4px 8px;text-align:left">{c}</{tag}>' for c in cells)+"</tr>")
    return "".join(out)+"</table>"
import datetime as _dt
_t0,_t1=_dt.date(2027,1,4),_dt.date(2027,4,14);_span=(_t1-_t0).days
def _pct(d): return round((d-_t0).days/_span*100,2)
_g=['<div id="gantt" style="min-width:1600px;font-size:13px">']
_g.append('<div style="display:flex;gap:8px;color:var(--mut);font-size:12px;padding:2px 0"><span style="width:340px;flex:none">工作包（負責人）</span><span style="flex:1;position:relative;height:16px">')
for _m,_lab in [(_dt.date(2027,1,4),"1月"),(_dt.date(2027,2,1),"2月"),(_dt.date(2027,3,1),"3月"),(_dt.date(2027,4,1),"4月")]:
    _g.append(f'<span style="position:absolute;left:{_pct(_m)}%">{_lab}</span>')
_g.append('</span><span style="width:130px;flex:none">起–訖・工作天</span></div>')
for _a,_b,_c in [(_dt.date(2027,2,4),_dt.date(2027,2,10),"#e4e4e7"),(_dt.date(2027,3,1),_dt.date(2027,3,1),"#e4e4e7"),(_dt.date(2027,4,5),_dt.date(2027,4,6),"#e4e4e7")]:
    _g.append(f'<div style="position:relative;height:0"><div style="position:absolute;left:calc(348px + (100% - 486px)*{_pct(_a)/100});width:calc((100% - 486px)*{(_b-_a).days+1}/{_span});top:0;height:1400px;background:{_c};opacity:.55;z-index:0"></div></div>')
for _r in rows[11:]:
    _c=[x.strip() for x in _r.strip("|").split("|")]
    if len(_c)<7 or not _c[4][:2].isdigit(): continue
    _a=_dt.date(2027,int(_c[4][:2]),int(_c[4][3:]));_b=_dt.date(2027,int(_c[5][:2]),int(_c[5][3:]))
    _g.append(f'<div style="display:flex;align-items:center;gap:8px;padding:3px 0;position:relative;z-index:1;border-bottom:1px solid #f4f4f5"><span style="width:340px;flex:none;line-height:1.35">{_c[0]} {_c[1]}（{_c[2]}）</span><span style="flex:1;position:relative;height:14px"><span style="position:absolute;left:{_pct(_a)}%;width:{max((_b-_a).days+1,1)/_span*100}%;height:14px;border-radius:3px;background:#18181b"></span></span><span style="width:130px;flex:none;color:var(--mut)">{_c[4]}–{_c[5]}・{_c[6]}天</span></div>')
_g.append("</div>")
_tasks=[]
for _r in rows[11:]:
    _c=[x.strip() for x in _r.strip("|").split("|")]
    if len(_c)<7 or not _c[4][:2].isdigit(): continue
    _tasks.append({"id":"t"+_c[0].replace(".","_"),"name":f"{_c[0]} {_c[1]}"+("" if "簽核" in _c[1] and _c[2]=="Howard" else f"（{_c[2]}）"),"start":f"2027-{_c[4]}","end":f"2027-{_c[5]}","progress":0})
import json as _json
html=html.replace("__GANTT_TASKS__",_json.dumps(_tasks,ensure_ascii=False))
html=html.replace("__WBS_TABLE__",tbl(rows[10:]))
pers=wbs.split("## 個人 WBS")[1].split("## ")[0]
ph=[]
for l in pers.splitlines():
    if l.startswith("### "): ph.append(f"<h3 style='font-size:13px;margin:12px 0 4px'>{l[4:]}</h3>")
    elif l.startswith("- "): ph.append(f"<div class='meta' style='font-size:12px;color:var(--txt)'>・{l[2:]}</div>")
html=html.replace("__WBS_PERSONAL__","".join(ph))
html=html.replace("__DATA__",json.dumps(data,ensure_ascii=False))
(root/"index.html").write_text(html,encoding="utf-8")
print("items",len(items),"sections",len(sections),"bytes",len(html.encode()))
