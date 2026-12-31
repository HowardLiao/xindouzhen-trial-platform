#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鑫鬥陣試營運當責平台 - 靜態站台建置腳本
產出整合型單一 HTML 檔案，包含當週當責聚焦、專案進度儀表板、全案 WBS 檢核表、
RACI 當責體系指南、甘特時程圖與治理簽核。
"""
import base64, json, pathlib, datetime as dt

root = pathlib.Path(__file__).parent

def b64(p):
    f = root / p
    if f.exists():
        return "data:image/png;base64," + base64.b64encode(f.read_bytes()).decode()
    return ""

# 16 位角色定義與備援
roles = [
    ("boss", "決策簽核", "Howard", "建洲"),
    ("tech", "技術負責人", "柏凱", "元翔、崇緯"),
    ("legal", "法遵負責人", "Howard", "建洲"),
    ("product", "產品負責人", "欣燁", "建洲"),
    ("ops", "營運負責人", "欣燁", "建洲"),
    ("csLead", "客服當責者", "欣燁", "晉杰"),
    ("cs", "客服人員", "晉杰", "玟儀"),
    ("risk", "風控負責人", "元翔", "柏凱"),
    ("finance", "金流／財務負責人", "建洲", "慈汶"),
    ("marketing", "行銷／名單負責人", "欣燁", "建洲"),
    ("store", "上架負責人", "建洲", "Howard"),
    ("admin", "行政／公司窗口", "建洲", "芮郗"),
    ("partnerLead", "鑫鬥陣窗口", "欣燁", "晉杰"),
    ("partner", "鑫鬥陣伙伴", "欣燁", "晉杰"),
    ("qa", "測試人員", "修哥", "待填"),
    ("art", "美術", "小禎", "欣燁"),
]

# 14 大章節細部檢核項目 (共 159 項)
S = [
    ("A","法遵與消費者保護","法遵",[
        "娛樂定位定案：點數不可兌現、不可轉讓、禁止私下交易|admin|admin",
        "服務條款、遊戲管理規則、退費規則定版|product|product",
        "隱私權政策與個資蒐集告知（目的、類別、保存、刪除窗口）|admin|admin",
        "定型化契約審閱期與未滿18歲法定代理人同意標示|product|product",
        "遊戲歷程與牌局紀錄保存至少30日可查詢|tech|tech",
        "廣告與商店文案紅線核對：不出現贏錢、出金、換現金暗示|marketing|marketing",
        "責任遊戲：儲值上限、冷靜期、自我限制入口|product|tech",
        "客訴與爭議處理法源與回覆時限寫入SOP|csLead|cs",
        "法遵文件版本管理與簽核留檔|admin|admin"
    ]),
    ("B","公司品牌與帳號","法遵",[
        "營業登記項目與經營主體確認|admin|admin",
        "平台名稱與商標權利狀態確認|admin|admin",
        "公司網域、官網、客服信箱與電話就緒|admin|tech",
        "Apple組織帳號與D-U-N-S資料補齊送件|store|admin",
        "Google Play組織帳號驗證送件|store|admin",
        "品牌素材定版：鬥陣聯盟遊戲Logo、HZ公司Logo|product|marketing",
        "對外聯絡窗口與媒體／主管機關回應流程|admin|admin",
        "公司文件與印鑑使用授權清單|admin|admin"
    ]),
    ("C","產品凍結","產品",[
        "試營運遊戲清單凍結（先1–2款）|product|tech",
        "玩法規則、台數與結算表定版公告|product|ops",
        "新手教學與快速配桌流程完成|product|tech",
        "排行榜、任務、送金幣等活動規格凍結|product|ops",
        "已知Bug清單與嚴重度分級、修復排程|tech|product",
        "版本凍結日與變更核准流程|product|tech",
        "測試報告簽核（規則、結算、斷線重連）|tech|qa"
    ]),
    ("D","技術／SRE／資安","技術",[
        "正式與測試環境分離、版號可追溯|tech|tech",
        "Server authoritative：洗牌、發牌、判定、結算在伺服器|tech|tech",
        "WebSocket連線、斷線重連、牌局恢復|tech|tech",
        "負載測試：同時在線、同時開桌、配桌等待時間|tech|ops",
        "資料庫備份與還原演練完成|tech|tech",
        "監控告警與值班on-call表上線|tech|ops",
        "WAF／DDoS防護、TLS、網域設定|tech|tech",
        "後台MFA、權限分級、操作稽核log|tech|risk",
        "金鑰與密鑰管理（不進版控、不貼聊天）|tech|tech",
        "弱點掃描／滲透測試與修復|tech|risk",
        "回滾方案與停機公告模板演練|tech|ops",
        "RNG與每局事件log可重播查核|risk|tech",
        "春節2/4–2/10研發與維運on-call輪值表（含津貼）|tech|ops"
    ]),
    ("E","防弊風控","防弊",[
        "多帳號與裝置指紋偵測|risk|tech",
        "同桌串通、故意輸分（chip dumping）偵測|risk|tech",
        "機器人／外掛偵測與處置流程|risk|tech",
        "異常儲值與異常贏分警示門檻|risk|finance",
        "封號、凍結、申訴與解封核准流程|risk|csLead",
        "風控案件日報與誤判回顧|risk|ops",
        "排行榜防刷與異常帳號排除|risk|product",
        "代理／推廣伙伴行為紅線：不兌現、不以輸贏抽成|risk|partnerLead",
        "疑似私下交易通報與證據保全|risk|cs",
        "封死桌內轉幣：全面隨機配桌、禁私密房轉幣|risk|tech",
        "實名手機驗證＋設備限制防刷（防模擬器/多開/腳本農幣）|risk|tech",
        "異常金幣即時凍結SOP（異常轉讓/輸贏異常）|risk|finance",
        "自動化鎖帳：異常代幣流動與輸贏閾值自動鎖帳，禁人工單點盯盤|risk|tech",
        "代理私下幣商監控：異常高頻贈點即凍結，條款明訂禁線下轉讓|risk|legal",
        "禁玩家間轉贈代幣／公會分紅（商店審查紅線）|product|tech"
    ]),
    ("F","金流","金流",[
        "第一期是否收費定案（建議先不收費或只發測試點數）|finance|finance",
        "App內點數販售走Apple IAP／Google Play Billing|finance|store",
        "點數定價、效期、不可兌現標示清楚|finance|product",
        "儲值入帳、補單、退款、chargeback流程|finance|csLead",
        "發票開立與對帳流程（每日）|finance|admin",
        "儲值上限與異常交易警示|finance|risk",
        "金流商／商店抽成試算與毛利確認|finance|boss",
        "客服查單權限最小化、不可自行承諾退費|csLead|cs",
        "IAP串接＋儲值失敗補單＋每日對帳與退款演練|finance|csLead",
        "送金幣綁定豆：不可轉移、設效期、不參與兌獎|product|tech",
        "手動補幣雙簽：Howard＋建洲雙簽才可補發，防內部生幣|finance|finance",
        "春節金流停擺緊急補點：日誌驗證先補點、對帳後補|finance|tech",
        "單日玩家輸贏上限告警|risk|finance"
    ]),
    ("G","客服人員的當責","值班",[
        "客服當責者定版：欣燁（備援晉杰）|csLead|csLead",
        "值班表、服務時段、尖峰加人與遞補|csLead|cs",
        "客訴分級P0–P3與SLA首回／結案時限|csLead|cs",
        "補償／退費／解封授權額度表，超額上呈Howard|csLead|csLead",
        "FAQ與話術庫定版，不得自創承諾|csLead|cs",
        "客服紅線簽收：不私加玩家、不代儲、不承諾兌現|csLead|cs",
        "每日營運日報：客訴量、重大案件、異常帳號|csLead|ops",
        "品質抽查與錯誤承諾糾正、回訓|csLead|cs",
        "客服KPI：首回時間、結案時間、重開率、升級正確率|csLead|ops",
        "客服單一渠道與公關應變SOP（禁回答變現問題）|csLead|cs",
        "常見問題Chatbot上線，攔截重複案件|csLead|tech",
        "試營運前兩週建洲進駐客服第二線支援|csLead|admin"
    ]),
    ("H","教導鑫鬥陣伙伴","人與培訓",[
        "T-14教材定版：操作手冊、FAQ話術、SOP、檢核表|partnerLead|product",
        "T-10授課：定位紅線、產品與後台操作|tech|partnerLead",
        "客服流程授課：分級、SLA、建單、升級|csLead|partner",
        "T-7實機沙盒演練：斷線、結算爭議、儲值未入帳|csLead|partner",
        "風控辨識演練：多帳號、故意輸分、異常儲值|risk|partner",
        "個資與資安：帳密保管、資料不外流、保密簽署|partner|partner",
        "T-3考核認證：筆試＋實機，由非本人判定|partnerLead|csLead",
        "考核通過才給正式權限，權限清單逐人簽收|tech|partnerLead",
        "未通過者只給測試帳號與補考安排|partnerLead|partner",
        "T0陪跑與T+7回訓：依客訴案例修正教材|csLead|partner"
    ]),
    ("I","試營運執行","值班",[
        "封閉邀請名單與白名單分批放量計畫|ops|marketing",
        "試營運公告：期間、清檔／點數保留、維護時段|ops|csLead",
        "每日檢討會：穩定度、防弊、客訴、留存|ops|csLead",
        "放量門檻：斷線率、配桌等待、重大Bug數|ops|tech",
        "指標儀表板：D1／D7留存、配桌成功率、完成局數|product|tech",
        "異常暫停與回滾決策人與判準|ops|ops",
        "試營運結束條件：轉正式／延長／回滾|ops|ops",
        "玩家回饋蒐集與版本修正排程|product|cs",
        "1/29白名單封測200人：驗證金流與伺服器承載，春節後再放量回流|ops|csLead",
        "1/29僅服務端熱更開服，不發新版App|tech|ops"
    ]),
    ("J","舊歡樂城客戶名單：兩份分流","名單發送",[
        "名單來源與原營運主體授權確認（未授權不抓）|marketing|marketing",
        "最小欄位抓取：不抓密碼、身分證、完整金流|tech|marketing",
        "可發送名單判定：同意明確、未退訂、滿18、未停權、聯絡有效|marketing|csLead",
        "待清理名單理由碼C01缺聯絡方式／C02重複|marketing|cs",
        "待清理C03未滿18或年齡不明／C04停權異常|risk|cs",
        "待清理C05已退訂（永久排除）／C06同意或授權不明|marketing|marketing",
        "待清理C07長期未登入分級處理|marketing|ops",
        "清理後轉移：理由消除＋客服當責複核＋留紀錄|csLead|marketing",
        "Send／No-Send閘門：試營運穩定、客服量能、退訂可用才首發|csLead|csLead",
        "分批發送、每日上限、退訂客訴超門檻即暫停|marketing|cs",
        "舊名單個資來源法律意見書：合法受讓鏈確認，不合規名單銷毀|admin|admin",
        "名單去識別化：真實個資放受控DB，檢核表只留ID與批次進度|tech|admin",
        "名單清理與分派由建洲負責|admin|marketing"
    ]),
    ("K","iOS／Android 雙平台上架","雙平台上架",[
        "上架負責人定版：建洲（備援Howard）|store|store",
        "Apple Developer組織帳號核准|store|admin",
        "Google Play開發者組織帳號核准與封閉測試要求|store|admin",
        "模擬棋牌定位申報與年齡分級正確|store|legal",
        "台灣遊戲分級登錄與警語|store|store",
        "隱私標籤（Apple）／Data safety（Google）與實際一致|store|tech",
        "帳號刪除功能App內可完成|product|tech",
        "商店文案、截圖、描述紅線核對|marketing|legal",
        "TestFlight／Play封閉測試給內部與鑫鬥陣演練|store|partnerLead",
        "送審時程預留退件修改，不壓試營運當週|store|ops",
        "Store Release Gate：雙平台正式版核准才公開與大量發送|store|store",
        "強制更新、發布暫停、版本回退機制|tech|store",
        "雙平台企業組織帳號核准（D-U-N-S＋棋牌上架合規審查）|store|admin",
        "W2休閒包預審：TestFlight與Google內部測試先行|store|tech",
        "雙平台提審W3（1/22前）通過，提審備註禁敏感字眼|store|legal"
    ]),
    ("L","簽核與演練","值班",[
        "Go／No-Go四方簽核：Howard、Howard、欣燁、建洲|admin|admin",
        "演練S1斷線掉局與牌局恢復|tech|cs",
        "演練S2結算爭議查核與回覆|risk|csLead",
        "演練S3儲值未入帳補單|finance|cs",
        "演練S4封號申訴與解封核准|risk|csLead",
        "演練S5疑似串通通報升級|risk|partner",
        "演練S6舊客戶要求停止接收／質疑資料來源|csLead|legal",
        "演練S7商店退件修改與重新送審|store|tech"
    ]),
    ("M","鑫鬥陣執行事項（8項）","人與培訓",[
        "M1名片設計定版（美術小禎設計、欣燁溝通，QR只連官方管道）|ops|art",
        "M1名片印製數量與發放紀錄|admin|partner",
        "M2試營運企劃書（欣燁主軸、建洲送簽）|ops|ops",
        "M2先送金幣機制：額度、條件、到期、防刷幣、不可兌現|product|partnerLead",
        "M2留存量測：D1／D7、首局完成、回訪誘因|ops|marketing",
        "M3原歡樂城玩家清單分批找回（試營運後）|marketing|partner",
        "M3原歡樂城代理清單分開，合法推廣定義先定案|partnerLead|partnerLead",
        "M4詢問鑫鬥陣：地推工作清單（地點、人力、物料）|ops|partnerLead",
        "M4地推排程、預算、KPI與紅線核准|partner|partner",
        "M5數位行銷企劃案（欣燁主軸、建洲送簽）|marketing|marketing",
        "M5數位行銷企劃案，未簽核不投放|admin|admin",
        "M6一般玩家排行榜規格（週／月榜、重置）|product|tech",
        "M6排行榜隱私opt-out與防刷榜獎勵規則|risk|product",
        "M7玩家溝通管道建站外（LINE社群／FB社團／Discord擇一）|csLead|partner",
        "M7站外版規與管理員排班：站外不免責、禁私下交易招攬|csLead|cs",
        "M8 App／Android儲值後開始玩：入帳確認→教學→快速配桌第一局|product|cs",
        "排行榜去金幣化：只排勝局/成就，獎勵僅稱號頭像框|product|risk",
        "代理改推廣員Affiliate：只算安裝固定費、簽防幣商切結|partnerLead|partnerLead",
        "站外開放社群首期禁止決策：只留1對1客服＋LINE OA單向公告|csLead|csLead",
        "美術素材驗收：修哥對接小禎點交（欣燁溝通）|qa|art"
    ]),
    ("N","分工與備援","人與培訓",[
        "欣燁6主責分工確認與備援安排|ops|ops",
        "客服當責與執行分離複核（欣燁當責、晉杰執行）|csLead|cs",
        "鑫鬥陣窗口與伙伴自核拆分（考核非本人判定）|partnerLead|csLead",
        "建洲金流對帳與上架發布複核分離|finance|store",
        "每角色備援人員填齊並完成交接清單|admin|ops",
        "人員分工重切決策：欣燁拆分、晉杰客服當責、建洲備援評估|ops|ops"
    ])
]

# 19 大待確認關鍵決策 Q1–Q19
questions = [
    ("Q1", "客服當責者人選", "欣燁（備援晉杰）"),
    ("Q2", "鑫鬥陣角色／人數／窗口", "窗口欣燁（備援晉杰）；人數待填"),
    ("Q3", "試營運起日（T0）", "2027-01-29（五）建議，1月底前；正式上線2027-04-01"),
    ("Q4", "第一期是否收費／測試點數", ""),
    ("Q5", "試營運企劃書交付日", ""),
    ("Q6", "先送金幣額度、效期與條件", ""),
    ("Q7", "舊客戶名單來源位置與授權", ""),
    ("Q8", "名單發送通道、每日上限、暫停門檻", ""),
    ("Q9", "上架地區與年齡政策", ""),
    ("Q10", "App內是否販售點數與定價", ""),
    ("Q11", "Apple／Google組織帳號與D-U-N-S現況", ""),
    ("Q12", "App形態與簽章保管方式", ""),
    ("Q13", "地推地點、人力與預算", ""),
    ("Q14", "數位行銷企劃案簽核時程", ""),
    ("Q15", "站外溝通管道選擇與管理員", ""),
    ("Q16", "分工與備援人選定案", ""),
    ("Q17", "人員分工重切是否採納（晉杰客服當責等）", ""),
    ("Q18", "站外開放社群首期是否禁止", ""),
    ("Q19", "臻禾後台登入帳號清單（每人一組帳密）", "待填")
]

# 36 個 WBS 任務完整結構化資料
WBS_TASKS = [
    {"wbs": "1.1", "task": "決策凍結：Q1–Q19 定案", "a": "欣燁", "r": "欣燁", "start": "2027-01-04", "end": "2027-01-07", "days": 4, "deliverable": "決策紀錄簽核", "gate": "M0"},
    {"wbs": "1.2", "task": "試營運企劃書（欣燁主軸、建洲送簽）", "a": "欣燁", "r": "欣燁、建洲", "start": "2027-01-04", "end": "2027-01-08", "days": 5, "deliverable": "企劃書核准版", "gate": "M0"},
    {"wbs": "1.3", "task": "數位行銷企劃案（欣燁主軸、建洲送簽）", "a": "欣燁", "r": "欣燁、建洲", "start": "2027-01-05", "end": "2027-01-15", "days": 9, "deliverable": "簽核文件（未簽不投放）", "gate": "M1"},
    {"wbs": "2.2", "task": "舊名單個資授權鏈法律意見", "a": "建洲", "r": "建洲", "start": "2027-01-05", "end": "2027-01-15", "days": 9, "deliverable": "意見書／不合規銷毀紀錄", "gate": "M1"},
    {"wbs": "2.3", "task": "條款、隱私、退費、定型化契約定版", "a": "欣燁", "r": "欣燁", "start": "2027-01-05", "end": "2027-01-15", "days": 9, "deliverable": "文件定版＋版本留檔", "gate": "M1"},
    {"wbs": "2.4", "task": "代理改推廣員定義與防幣商切結", "a": "欣燁", "r": "欣燁", "start": "2027-01-08", "end": "2027-01-20", "days": 9, "deliverable": "切結書範本", "gate": "M2"},
    {"wbs": "2.5", "task": "站外社群首期政策定案", "a": "欣燁", "r": "欣燁", "start": "2027-01-04", "end": "2027-01-07", "days": 4, "deliverable": "決策紀錄（Q18）", "gate": "M0"},
        {"wbs": "3.0", "task": "申請 Domain 與公司官網／客服通道就緒（現正核心焦點）", "a": "建洲", "r": "建洲、柏凱", "start": "2027-01-04", "end": "2027-01-10", "days": 5, "deliverable": "網域所有權證明＋DNS SSL 解析＋客服通道", "gate": "M0"},
    {"wbs": "3.1", "task": "Apple 組織帳號＋D-U-N-S 送件核准", "a": "建洲", "r": "建洲", "start": "2027-01-04", "end": "2027-01-20", "days": 13, "deliverable": "帳號核准通知", "gate": "M1"},
    {"wbs": "3.2", "task": "Google Play 組織帳號驗證", "a": "建洲", "r": "建洲", "start": "2027-01-04", "end": "2027-01-20", "days": 13, "deliverable": "帳號核准通知", "gate": "M1"},
    {"wbs": "3.3", "task": "後台帳號權限開通（每人一組帳密、權限分級）", "a": "柏凱", "r": "建洲", "start": "2027-01-05", "end": "2027-01-15", "days": 9, "deliverable": "帳號開通清單", "gate": "M1"},
    {"wbs": "3.4", "task": "名片設計（美術小禎設計、欣燁溝通）印製", "a": "欣燁", "r": "美術", "start": "2027-01-08", "end": "2027-01-22", "days": 11, "deliverable": "名片成品＋發放紀錄", "gate": "M2"},
    {"wbs": "4.1", "task": "遊戲清單與規則結算凍結", "a": "欣燁", "r": "柏凱", "start": "2027-01-05", "end": "2027-01-22", "days": 14, "deliverable": "規格凍結版", "gate": "M2"},
    {"wbs": "4.2", "task": "Server authoritative、斷線重連、RNG log", "a": "柏凱", "r": "柏凱", "start": "2027-01-05", "end": "2027-01-25", "days": 15, "deliverable": "測試報告", "gate": "M3"},
    {"wbs": "4.3", "task": "防轉幣：隨機配桌、禁私密房轉幣", "a": "元翔", "r": "柏凱", "start": "2027-01-08", "end": "2027-01-25", "days": 12, "deliverable": "風控驗證報告", "gate": "M3"},
    {"wbs": "4.4", "task": "實名手機驗證＋設備限制防刷", "a": "元翔", "r": "柏凱", "start": "2027-01-08", "end": "2027-01-25", "days": 12, "deliverable": "防刷測試報告", "gate": "M3"},
    {"wbs": "4.5", "task": "送金幣綁定豆與排行榜去金幣化", "a": "欣燁", "r": "柏凱", "start": "2027-01-08", "end": "2027-01-25", "days": 12, "deliverable": "活動規格＋上線版", "gate": "M3"},
    {"wbs": "4.6", "task": "IAP／Play Billing、補單、對帳、退款演練", "a": "建洲", "r": "欣燁", "start": "2027-01-08", "end": "2027-01-27", "days": 14, "deliverable": "對帳表＋演練紀錄", "gate": "M3"},
    {"wbs": "4.7", "task": "負載測試、備份還原、監控告警、回滾演練", "a": "柏凱", "r": "修哥", "start": "2027-01-15", "end": "2027-01-27", "days": 9, "deliverable": "測試與演練報告", "gate": "M3"},
    {"wbs": "4.8", "task": "弱掃／滲透與修復複測", "a": "柏凱", "r": "修哥", "start": "2027-01-15", "end": "2027-01-27", "days": 9, "deliverable": "複測通過報告", "gate": "M3"},
    {"wbs": "4.9", "task": "異常金幣凍結 SOP 與風控日報", "a": "元翔", "r": "建洲", "start": "2027-01-15", "end": "2027-01-28", "days": 10, "deliverable": "SOP 定版", "gate": "M3"},
    {"wbs": "5.1", "task": "客服 SOP、話術、SLA、授權額度表", "a": "欣燁", "r": "晉杰", "start": "2027-01-08", "end": "2027-01-20", "days": 9, "deliverable": "SOP 定版＋紅線簽收", "gate": "M2"},
    {"wbs": "5.2", "task": "鑫鬥陣教材 T-14 定版", "a": "欣燁", "r": "欣燁", "start": "2027-01-08", "end": "2027-01-15", "days": 6, "deliverable": "教材包", "gate": "M1"},
    {"wbs": "5.3", "task": "鑫鬥陣授課 T-10～T-7 演練", "a": "欣燁", "r": "晉杰", "start": "2027-01-19", "end": "2027-01-22", "days": 4, "deliverable": "出席＋演練紀錄", "gate": "M2"},
    {"wbs": "5.4", "task": "鑫鬥陣考核 T-3 與權限簽收", "a": "欣燁", "r": "晉杰", "start": "2027-01-26", "end": "2027-01-28", "days": 3, "deliverable": "考核結果＋權限清單", "gate": "M3"},
    {"wbs": "5.5", "task": "Go/No-Go 四方簽核與 S1–S7 演練", "a": "建洲", "r": "建洲", "start": "2027-01-26", "end": "2027-01-28", "days": 3, "deliverable": "簽核＋演練紀錄", "gate": "M3"},
    {"wbs": "6.1", "task": "封閉試營運第一批邀請", "a": "欣燁", "r": "欣燁", "start": "2027-01-29", "end": "2027-02-03", "days": 4, "deliverable": "邀請名單＋日報", "gate": "T0"},
    {"wbs": "6.2", "task": "試營運陪跑、每日檢討、放量決策", "a": "欣燁", "r": "晉杰", "start": "2027-01-29", "end": "2027-02-26", "days": 16, "deliverable": "D1/D7 留存報告", "gate": "M5"},
    {"wbs": "6.3", "task": "舊歡樂城名單兩份分流（可發送／待清理）", "a": "欣燁", "r": "晉杰", "start": "2027-02-01", "end": "2027-02-19", "days": 10, "deliverable": "兩份名單＋理由碼", "gate": "M5"},
    {"wbs": "6.4", "task": "地推工作清單詢問與排程預算", "a": "欣燁", "r": "欣燁", "start": "2027-02-01", "end": "2027-02-19", "days": 10, "deliverable": "地推計畫核准", "gate": "M5"},
    {"wbs": "6.5", "task": "Send/No-Send 閘門與分批發送", "a": "欣燁", "r": "欣燁", "start": "2027-03-02", "end": "2027-03-19", "days": 14, "deliverable": "發送紀錄＋退訂監控", "gate": "M6"},
    {"wbs": "7.1", "task": "商店文案、隱私標籤、年齡分級、台灣分級登錄（現正進行）", "a": "建洲", "r": "建洲", "start": "2027-01-04", "end": "2027-01-15", "days": 9, "deliverable": "送審包＋分級登錄證明（建洲主責現正進行）", "gate": "M1"},
    {"wbs": "7.2", "task": "TestFlight／Google Play 封閉測試建置與發布", "a": "建洲", "r": "建洲、修哥", "start": "2027-01-08", "end": "2027-01-22", "days": 11, "deliverable": "封測版本＋內部演練報告", "gate": "M2"},
    {"wbs": "7.3", "task": "雙平台正式版提審、退件修改與核准取得（最晚一月底完成）", "a": "建洲", "r": "建洲、柏凱", "start": "2027-01-12", "end": "2027-01-29", "days": 14, "deliverable": "雙平台核准通知（建洲當責，最晚一月底前完成）", "gate": "T0"},
    {"wbs": "7.4", "task": "強制更新、發布暫停、版本回退機制演練", "a": "建洲", "r": "建洲、柏凱", "start": "2027-01-18", "end": "2027-01-28", "days": 9, "deliverable": "版本控制與回退演練紀錄", "gate": "M3"},
    {"wbs": "8.1", "task": "正式上線 4/1 與行銷投放", "a": "欣燁", "r": "欣燁", "start": "2027-04-01", "end": "2027-04-01", "days": 1, "deliverable": "上線公告", "gate": "M8"},
    {"wbs": "8.2", "task": "上線陪跑 Hypercare", "a": "欣燁", "r": "晉杰", "start": "2027-04-01", "end": "2027-04-14", "days": 8, "deliverable": "結案報告", "gate": "M9"}
]

# 11 個週次排程定義
WEEKS = [
    {"id": "W1", "topic": "決策凍結", "name": "第 1 週 (W1) 決策凍結", "badge": "01/04–01/08", "range": "01-04（一）～ 01-08（五）", "start": "2027-01-04", "end": "2027-01-08", "days": "5天", "focus": "Q1–Q19 決策凍結、企劃書初版送簽、雙平台組織帳號與送審包建置（建洲主責現正進行）", "milestone": "M0 決策凍結 (01-07)", "dep": "無"},
    {"id": "W2", "topic": "法遵與帳號", "name": "第 2 週 (W2) 法遵與帳號", "badge": "01/11–01/15", "range": "01-11（一）～ 01-15（五）", "start": "2027-01-11", "end": "2027-01-15", "days": "5天", "focus": "條款定版、教材 T-14、雙平台商店文案分級包送件、TestFlight 封測發布（建洲）", "milestone": "M1 法遵帳號 (01-15)", "dep": "W1 決策"},
    {"id": "W3", "topic": "產品凍結", "name": "第 3 週 (W3) 產品凍結", "badge": "01/18–01/22", "range": "01-18（一）～ 01-22（五）", "start": "2027-01-18", "end": "2027-01-22", "days": "5天", "focus": "產品規格凍結、名片印製、雙平台提審進入審查、封測演練、防轉幣驗證", "milestone": "M2 產品凍結 (01-22)", "dep": "W2 法遵定版"},
    {"id": "W4", "topic": "培訓考核", "name": "第 4 週 (W4) 培訓考核與演練", "badge": "01/25–01/28", "range": "01-25（一）～ 01-28（四）", "start": "2027-01-25", "end": "2027-01-28", "days": "4天", "focus": "雙平台審查追蹤與退件修改衝刺（最晚 1/29 核准）、壓測弱掃、考核 T-3、簽核", "milestone": "M3 培訓考核完成 (01-28)", "dep": "W3 產品凍結"},
    {"id": "T0", "topic": "封測啟動", "name": "試營運日 (T0 封測啟動)", "badge": "01/29", "range": "01-29（五）", "start": "2027-01-29", "end": "2027-01-29", "days": "1天", "focus": "白名單封測 200 人啟動、雙平台核准就緒（最晚一月底完成，建洲當責）、值班啟動", "milestone": "M4 試營運啟動 T0 (01-29)", "dep": "Go 簽核"},
    {"id": "W5-W6", "topic": "春節守備", "name": "第 5–6 週 (春節守備)", "badge": "02/01–02/10", "range": "02-01（一）～ 02-10（三）", "start": "2027-02-01", "end": "2027-02-10", "days": "3天+春節值班", "focus": "首週數據檢討、名單分流啟動、春節值班（客服/風控/技術各 1 人）", "milestone": "春節無休維運守備", "dep": "T0 試營運"},
    {"id": "W7-W8", "topic": "穩定放量", "name": "第 7–8 週 穩定放量", "badge": "02/11–02/26", "range": "02-11（四）～ 02-26（五）", "start": "2027-02-11", "end": "2027-02-26", "days": "12天", "focus": "放量決策、名單兩份分流完成、地推計畫、商店送審包、封閉測試", "milestone": "M5 試營運穩定 (02-28)", "dep": "春節後"},
    {"id": "W9-W11", "topic": "名單發送", "name": "第 9–11 週 名單發送與送審", "badge": "03/02–03/19", "range": "03-02（二）～ 03-19（五）", "start": "2027-03-02", "end": "2027-03-19", "days": "14天", "focus": "舊名單分批發送（春節後、每日上限、退訂監控）、正式版送審", "milestone": "M6 名單分批發送 (03-02)", "dep": "Send 閘門"},
    {"id": "W12", "topic": "雙平台核准", "name": "第 12 週 雙平台核准", "badge": "03/22–03/26", "range": "03-22（一）～ 03-26（五）", "start": "2027-03-22", "end": "2027-03-26", "days": "5天", "focus": "雙平台核准確認（3/25）、退件修改緩衝", "milestone": "M7 雙平台正式版核准 (03-25)", "dep": "送審"},
    {"id": "W13", "topic": "正式上線", "name": "第 13 週 公開上線", "badge": "03/29–04/01", "range": "03-29（一）～ 04-01（四）", "start": "2027-03-29", "end": "2027-04-01", "days": "4天", "focus": "發布演練、行銷投放準備、4/1 正式上線", "milestone": "M8 正式上線 (04-01)", "dep": "雙平台核准"},
    {"id": "Hypercare", "topic": "陪跑結案", "name": "上線陪跑 Hypercare", "badge": "04/02–04/14", "range": "04-02（五）～ 04-14（三）", "start": "2027-04-02", "end": "2027-04-14", "days": "7天", "focus": "Hypercare 守備、結案報告、轉常態營運", "milestone": "M9 陪跑結束 (04-14)", "dep": "正式上線"}
]

# 10 大里程碑清單
MILESTONES = [
    {"id": "M0", "name": "決策凍結", "date": "2027-01-07", "desc": "Q1–Q19 定案、企劃書與政策凍結"},
    {"id": "M1", "name": "法遵帳號", "date": "2027-01-15", "desc": "條款定版、雙平台組織帳號送件、後台開通"},
    {"id": "M2", "name": "產品凍結", "date": "2027-01-22", "desc": "遊戲規格、防轉幣機制、客服SOP定案"},
    {"id": "M3", "name": "培訓考核", "date": "2027-01-28", "desc": "壓測弱掃、T-3考核認證、Go/No-Go簽核"},
    {"id": "T0", "name": "試營運與雙平台核准", "date": "2027-01-29", "desc": "雙平台最晚一月底完成核准（建洲當責）、白名單開服"},
    {"id": "M5", "name": "試營運穩定", "date": "2027-02-28", "desc": "留存、斷線率、SLA達放量門檻"},
    {"id": "M6", "name": "名單發送", "date": "2027-03-02", "desc": "Send閘門通過、舊歡樂城名單分批發送"},
    {"id": "M7", "name": "公開放量上架", "date": "2027-03-25", "desc": "雙平台已於1月底核准就緒，03-25 正式開放商店公開下載與放量"},
    {"id": "M8", "name": "正式上線", "date": "2027-04-01", "desc": "行銷正式投放、公開運營全面啟動"},
    {"id": "M9", "name": "陪跑結束", "date": "2027-04-14", "desc": "Hypercare 結案、轉入常態營運"}
]

items = []
sections = []
for sid, title, gate, arr in S:
    sections.append({"id": sid, "title": title, "gate": gate})
    for i, it in enumerate(arr, 1):
        t, a, r = it.split("|")
        items.append({"id": f"{sid}{i}", "section": sid, "title": t, "a": a, "r": r})

DATA = {
    "roles": [{"key": k, "label": l, "name": n, "backup": b} for k, l, n, b in roles],
    "sections": sections,
    "items": items,
    "questions": [{"id": q, "label": l, "preset": p} for q, l, p in questions],
    "wbs": WBS_TASKS,
    "weeks": WEEKS,
    "milestones": MILESTONES
}

# 準備甘特圖任務資料
gantt_tasks = []
for t in WBS_TASKS:
    gantt_tasks.append({
        "id": "t" + t["wbs"].replace(".", "_"),
        "name": f"{t['wbs']} {t['task']}（A:{t['a']}）",
        "start": t["start"],
        "end": t["end"],
        "progress": 0,
        "custom_class": "gantt-bar-" + t["gate"].lower()
    })

# 讀取 WBS.md 生成原始表格備援
wbs_path = root / "WBS.md"
wbs_table_html = ""
wbs_personal_html = ""
if wbs_path.exists():
    wbs_raw = wbs_path.read_text(encoding="utf-8")
    rows = [l for l in wbs_raw.splitlines() if l.startswith("| ") and "---" not in l]
    if len(rows) > 10:
        tbl_out = ['<table class="wbs-table">']
        for idx, r in enumerate(rows[10:]):
            cells = [c.strip() for c in r.strip("|").split("|")]
            tag = "th" if idx == 0 else "td"
            tbl_out.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in cells) + "</tr>")
        tbl_out.append("</table>")
        wbs_table_html = "".join(tbl_out)

    if "## 個人 WBS" in wbs_raw:
        pers = wbs_raw.split("## 個人 WBS")[1].split("## ")[0]
        ph = []
        for l in pers.splitlines():
            if l.startswith("### "):
                ph.append(f"<h3 class='pers-title'>{l[4:]}</h3>")
            elif l.startswith("- "):
                ph.append(f"<div class='pers-item'>・{l[2:]}</div>")
        wbs_personal_html = "".join(ph)

# 嵌入 Logo
game_logo_b64 = b64("assets/game-logo-douzhen-lianmeng.png")
hz_logo_b64 = b64("assets/company-logo-hz.png")

# 輸出主頁面 HTML
HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>鑫鬥陣試營運當責平台 ｜ 全案進度與當週當責聚焦</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/frappe-gantt/dist/frappe-gantt.css">
<style>
:root {
  --bg: #f8fafc;
  --card: #ffffff;
  --card-subtle: #f1f5f9;
  --line: #e2e8f0;
  --line-strong: #cbd5e1;
  --txt: #0f172a;
  --mut: #64748b;
  --acc: #0f172a;
  --gold: #d97706;
  --gold-bg: #fef3c7;
  --ok: #16a34a;
  --ok-bg: #dcfce7;
  --bad: #dc2626;
  --bad-bg: #fee2e2;
  --warn: #ea580c;
  --warn-bg: #ffedd5;
  --soft: #f8fafc;
  --radius: 10px;
  --radius-sm: 6px;
  --shadow-sm: 0 1px 2px 0 rgb(0 0 0 / 0.05);
  --shadow: 0 4px 6px -1px rgb(0 0 0 / 0.07), 0 2px 4px -2px rgb(0 0 0 / 0.05);
}

* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", sans-serif;
  background: var(--bg);
  color: var(--txt);
  font-size: 14px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* 頂部常駐 Header */
.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--line);
}
.topbar-in {
  max-width: 1280px;
  margin: auto;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;
}
.logos { display: flex; align-items: center; gap: 8px; }
.company-logo { width: 38px; height: 38px; object-fit: contain; border-radius: var(--radius-sm); border: 1px solid var(--line); background: #fff; cursor: pointer; }
.game-logo { width: 36px; height: 36px; object-fit: contain; border-radius: var(--radius-sm); background: #fff; }
.brand h1 { font-size: 17px; font-weight: 700; margin: 0; color: var(--txt); letter-spacing: -0.01em; }
.brand p { font-size: 12px; color: var(--mut); margin: 0; }
.spacer { flex: 1; }

.topbar-actions { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--acc);
  color: #fff;
  border: 1px solid var(--acc);
  border-radius: var(--radius-sm);
  padding: 6px 12px;
  font-size: 13px;
  font-weight: 500;
  cursor: pointer;
  transition: all .15s ease;
  white-space: nowrap;
}
.btn:hover { opacity: 0.9; transform: translateY(-1px); }
.btn.ghost { background: #fff; color: var(--txt); border-color: var(--line-strong); }
.btn.ghost:hover { background: var(--card-subtle); }
.btn.accent { background: var(--gold); border-color: var(--gold); color: #fff; }
.btn.sm { padding: 4px 8px; font-size: 12px; }

/* 頂部四分頁導覽列 */
.nav-tabs-wrap {
  background: #fff;
  border-bottom: 1px solid var(--line);
  position: sticky;
  top: 59px;
  z-index: 30;
}
.nav-tabs {
  max-width: 1280px;
  margin: auto;
  display: flex;
  gap: 4px;
  padding: 6px 16px;
  overflow-x: auto;
}
.tab-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: transparent;
  border: 1px solid transparent;
  border-radius: var(--radius-sm);
  padding: 8px 14px;
  font-size: 13.5px;
  font-weight: 600;
  color: var(--mut);
  cursor: pointer;
  white-space: nowrap;
  transition: all .15s;
}
.tab-btn:hover { color: var(--txt); background: var(--card-subtle); }
.tab-btn.active {
  color: var(--txt);
  background: var(--card-subtle);
  border-color: var(--line);
  box-shadow: var(--shadow-sm);
}

/* 主佈局容器 */
.layout {
  max-width: 1280px;
  margin: auto;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* 卡片基礎 */
.card {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 16px 18px;
  box-shadow: var(--shadow-sm);
}
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 14px;
  gap: 10px;
}
.card-title {
  font-size: 15px;
  font-weight: 700;
  color: var(--txt);
  margin: 0;
  display: flex;
  align-items: center;
  gap: 8px;
}
.card-desc { font-size: 12.5px; color: var(--mut); margin: 3px 0 0; }

/* 儀表板總覽指標列 */
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 12px;
}
.kpi-card {
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 14px 16px;
  background: #fff;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.kpi-label { font-size: 12px; font-weight: 600; color: var(--mut); text-transform: uppercase; letter-spacing: 0.04em; }
.kpi-val { font-size: 26px; font-weight: 800; color: var(--txt); margin: 4px 0; line-height: 1.1; }
.kpi-sub { font-size: 12px; color: var(--mut); display: flex; align-items: center; gap: 4px; }
.kpi-countdown { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-weight: 700; color: var(--gold); }

/* 全案里程碑推進軸 */
.milestones-track {
  display: flex;
  gap: 8px;
  overflow-x: auto;
  padding: 6px 2px 10px;
}
.ms-node {
  flex: 1;
  min-width: 110px;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  background: #fff;
  transition: all .2s;
  position: relative;
}
.ms-node.current {
  border-color: var(--gold);
  background: #fffdf5;
  box-shadow: 0 0 0 2px rgba(217,119,6,0.15);
}
.ms-node.done { border-color: var(--ok); background: #f0fdf4; }
.ms-code { font-size: 11px; font-weight: 800; color: var(--mut); display: block; }
.ms-node.current .ms-code { color: var(--gold); }
.ms-node.done .ms-code { color: var(--ok); }
.ms-name { font-size: 13px; font-weight: 700; color: var(--txt); margin: 2px 0; }
.ms-date { font-size: 11.5px; color: var(--mut); }

/* 當責指南醒目條 */
.accountability-banner {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
  color: #fff;
  border-radius: var(--radius);
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.ac-header { display: flex; align-items: baseline; justify-content: space-between; flex-wrap: wrap; gap: 8px; }
.ac-title { font-size: 16px; font-weight: 700; color: #fff; margin: 0; display: flex; align-items: center; gap: 8px; }
.ac-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 12px;
}
.ac-box {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: var(--radius-sm);
  padding: 12px 14px;
}
.ac-tag {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 99px;
  font-size: 11px;
  font-weight: 700;
  margin-bottom: 6px;
}
.ac-box.a .ac-tag { background: #f59e0b; color: #000; }
.ac-box.r .ac-tag { background: #38bdf8; color: #000; }
.ac-box.b .ac-tag { background: #a78bfa; color: #000; }
.ac-box h4 { margin: 0 0 4px; font-size: 13.5px; font-weight: 700; }
.ac-box p { margin: 0; font-size: 12px; color: #cbd5e1; line-height: 1.45; }

/* 當週行動聚焦行動中心 */
.week-selector-bar {
  display: flex;
  gap: 6px;
  overflow-x: auto;
  padding-bottom: 8px;
  margin-bottom: 12px;
}
.week-pill {
  border: 1px solid var(--line);
  background: #fff;
  border-radius: 99px;
  padding: 6px 14px;
  font-size: 12.5px;
  font-weight: 600;
  color: var(--mut);
  cursor: pointer;
  white-space: nowrap;
  transition: all .15s;
}
.week-pill:hover { border-color: var(--line-strong); color: var(--txt); }
.week-pill.active {
  background: var(--acc);
  color: #fff;
  border-color: var(--acc);
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}
.week-pill.now-marker::after {
  content: "（當前）";
  font-size: 10px;
  margin-left: 2px;
  color: var(--gold);
}
.week-pill.active.now-marker::after { color: #fef08a; }

.week-overview-strip {
  background: var(--card-subtle);
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 12px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  margin-bottom: 16px;
}
.wos-info b { font-size: 14.5px; color: var(--txt); }
.wos-meta { font-size: 12.5px; color: var(--mut); margin-top: 2px; }

/* 當週任務分組 (Group by A 當責者) */
.accountable-groups {
  display: flex;
  flex-direction: column;
  gap: 16px;
}
.ag-card {
  border: 1px solid var(--line);
  border-radius: var(--radius);
  background: #fff;
  overflow: hidden;
}
.ag-header {
  background: #f8fafc;
  border-bottom: 1px solid var(--line);
  padding: 10px 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}
.ag-owner {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14.5px;
  font-weight: 700;
  color: var(--txt);
}
.ag-owner-badge {
  background: var(--acc);
  color: #fff;
  padding: 2px 8px;
  border-radius: 99px;
  font-size: 11px;
}
.ag-counts { font-size: 12px; color: var(--mut); }

.task-list { display: flex; flex-direction: column; }
.task-row {
  border-bottom: 1px solid var(--line);
  padding: 12px 16px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  transition: background .15s;
}
.task-row:last-child { border-bottom: none; }
.task-row:hover { background: #fafafa; }
.task-row.done-row { background: #fcfdfc; }
.task-row.done-row .task-title { text-decoration: line-through; color: var(--mut); }

.task-main {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}
.task-checkbox {
  width: 18px;
  height: 18px;
  margin-top: 2px;
  cursor: pointer;
  accent-color: var(--acc);
}
.task-content { flex: 1; min-width: 0; }
.task-badge-due {
  display: inline-flex;
  align-items: center;
  background: var(--bad-bg);
  color: var(--bad);
  font-size: 11px;
  font-weight: 700;
  padding: 1px 6px;
  border-radius: 4px;
  margin-right: 6px;
}
.task-badge-ongoing {
  display: inline-flex;
  align-items: center;
  background: #e0f2fe;
  color: #0369a1;
  font-size: 11px;
  font-weight: 700;
  padding: 1px 6px;
  border-radius: 4px;
  margin-right: 6px;
}
.task-code { font-weight: 700; color: var(--txt); margin-right: 6px; }
.task-title { font-weight: 600; font-size: 13.5px; color: var(--txt); }
.task-deliverable {
  margin-top: 4px;
  font-size: 12.5px;
  color: #b45309;
  background: var(--gold-bg);
  padding: 4px 8px;
  border-radius: var(--radius-sm);
  display: inline-block;
  font-weight: 600;
}
.task-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 12px;
  color: var(--mut);
  margin-top: 6px;
  align-items: center;
}
.task-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

/* 狀態選擇器 */
select.status-select {
  padding: 3px 8px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--line-strong);
  font-size: 12px;
  background: #fff;
  font-weight: 600;
}
select.status-select.todo { color: var(--mut); }
select.status-select.doing { color: #0284c7; background: #f0f9ff; }
select.status-select.done { color: var(--ok); background: var(--ok-bg); }
select.status-select.blocked { color: var(--bad); background: var(--bad-bg); font-weight: 700; }

/* 詳情摺疊區 */
.task-details {
  background: var(--card-subtle);
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
  margin-top: 6px;
  font-size: 12.5px;
}
.task-form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 8px;
  margin-top: 8px;
}
.task-form-grid label {
  display: flex;
  flex-direction: column;
  gap: 3px;
  font-size: 11.5px;
  font-weight: 600;
  color: var(--mut);
}
.task-form-grid input, .task-form-grid select {
  padding: 5px 8px;
  border: 1px solid var(--line);
  border-radius: 4px;
  font-size: 12px;
  background: #fff;
}

/* 阻塞卡點區 */
.blockers-box {
  border: 1px solid #fecaca;
  background: #fff5f5;
  border-radius: var(--radius);
  padding: 14px 16px;
}
.blockers-box h3 {
  margin: 0 0 8px;
  font-size: 14px;
  color: var(--bad);
  display: flex;
  align-items: center;
  gap: 6px;
}

/* 角色與負荷矩陣 (RACI 看板) */
.roles-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
  gap: 12px;
}
.role-card {
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  padding: 12px 14px;
  background: #fff;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.role-card.warning-load {
  border-color: #fca5a5;
  background: #fffafa;
}
.role-name { font-size: 14px; font-weight: 700; color: var(--txt); }
.role-role { font-size: 12px; color: var(--mut); margin-bottom: 8px; }
.role-backup { font-size: 11.5px; color: var(--mut); margin-top: 4px; }
.role-badges { display: flex; gap: 6px; margin: 8px 0; }
.badge-a { background: var(--acc); color: #fff; padding: 2px 7px; border-radius: 99px; font-size: 11px; font-weight: 700; }
.badge-r { background: var(--line); color: var(--txt); padding: 2px 7px; border-radius: 99px; font-size: 11px; font-weight: 600; }

/* 檢核表工具列 */
.toolbar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  background: #fff;
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 10px 14px;
  position: sticky;
  top: 107px;
  z-index: 20;
}
.toolbar input, .toolbar select {
  padding: 7px 10px;
  border: 1px solid var(--line-strong);
  border-radius: var(--radius-sm);
  font-size: 13px;
  background: #fff;
}
.toolbar input[type="search"] { flex: 2; min-width: 180px; }

/* 緊湊單行檢核表 */
.checklist-table {
  width: 100%;
  border-collapse: collapse;
  background: #fff;
  border: 1px solid var(--line);
  border-radius: var(--radius);
  overflow: hidden;
  font-size: 13px;
}
.checklist-table th {
  background: #f8fafc;
  padding: 10px 12px;
  text-align: left;
  font-weight: 700;
  color: var(--mut);
  border-bottom: 1px solid var(--line);
  font-size: 12px;
}
.checklist-table td {
  padding: 10px 12px;
  border-bottom: 1px solid var(--line);
  vertical-align: middle;
}
.checklist-table tr:hover { background: #fafafa; }
.checklist-table tr.row-done { background: #fdfdfd; }
.checklist-table tr.row-done .cl-title { text-decoration: line-through; color: var(--mut); }

/* 甘特圖容器 */
.gantt-wrap {
  overflow-x: auto;
  border: 1px solid var(--line);
  border-radius: var(--radius-sm);
  background: #fff;
  padding: 12px;
}

/* 簡報模式 (Presentation Mode) */
body.presentation-mode {
  font-size: 16px;
  background: #f1f5f9;
}
body.presentation-mode .topbar-actions .btn:not(#exitPresentBtn) { display: none; }
body.presentation-mode .toolbar { display: none; }
body.presentation-mode .nav-tabs-wrap { display: none; }
body.presentation-mode .card { padding: 22px 24px; }
body.presentation-mode .task-title { font-size: 16px; }
body.presentation-mode .task-deliverable { font-size: 14px; }
body.presentation-mode .kpi-val { font-size: 34px; }

/* 登入彈窗 */
.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.6);
  backdrop-filter: blur(4px);
  z-index: 100;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
}
.modal-box {
  background: #fff;
  border-radius: var(--radius);
  max-width: 420px;
  width: 100%;
  padding: 24px;
  box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.2);
}

/* RWD 自適應 */
@media (max-width: 768px) {
  .topbar-in { flex-direction: column; align-items: flex-start; gap: 8px; }
  .topbar-actions { width: 100%; justify-content: space-between; }
  .layout { padding: 10px; }
  .kpi-grid { grid-template-columns: 1fr 1fr; }
  .toolbar { position: static; }
  .checklist-table th:nth-child(4), .checklist-table td:nth-child(4) { display: none; }
}
</style>
</head>
<body>

<!-- 頂部常駐導覽列 -->
<header class="topbar">
  <div class="topbar-in">
    <div class="logos">
      <img class="company-logo" src="__HZ_LOGO__" alt="HZ 公司 Logo" title="HZ 公司 Logo">
      <img class="game-logo" src="__GAME_LOGO__" alt="鬥陣聯盟 Logo" title="鬥陣聯盟 遊戲 Logo">
    </div>
    <div class="brand">
      <h1>鑫鬥陣試營運當責平台</h1>
      <p>專案進度即時掌握・A 當責與 R 執行精確分工</p>
    </div>
    <div class="spacer"></div>
    <div class="topbar-actions">
      <span id="healthLightBadge" class="btn ghost sm" style="cursor:default" title="全案健康度燈號">🟡 黃燈推進中</span>
      <button class="btn ghost sm" id="copyWeekSummaryBtn" onclick="copyWeekReport()" title="複製本週晨會或群組報告">📋 複製本週通報</button>
      <button class="btn ghost sm" id="presentToggleBtn" onclick="togglePresentation()">📺 會議模式</button>
      <button class="btn sm" id="userBtn" onclick="openLogin()">👤 登入／切換身分</button>
    </div>
  </div>
</header>

<!-- 頂部頁籤列 -->
<nav class="nav-tabs-wrap">
  <div class="nav-tabs">
    <button class="tab-btn active" data-tab="weekly" onclick="switchTab('weekly')">🎯 當週當責與戰情總覽</button>
    <button class="tab-btn" data-tab="checklist" onclick="switchTab('checklist')">📋 全案 WBS 檢核表 (159項)</button>
    <button class="tab-btn" data-tab="governance" onclick="switchTab('governance')">🛡️ 什麼是當責？角色與治理</button>
    <button class="tab-btn" data-tab="gantt" onclick="switchTab('gantt')">📊 甘特時程表</button>
  </div>
</nav>

<div class="layout">

  <!-- ==================== 頁籤 1：當週當責與戰情總覽 ==================== -->
  <section id="tab-weekly" class="tab-content">
    <!-- 專案重大現狀橫幅：工程完工，聚焦 Domain 與送審 -->
    <div style="background: linear-gradient(135deg, #064e3b 0%, #065f46 100%); color: #fff; border-radius: var(--radius); padding: 16px 20px; margin-bottom: 16px; border: 1px solid #059669; box-shadow: var(--shadow);">
      <div style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;">
        <div style="display: flex; align-items: center; gap: 12px;">
          <span style="font-size: 26px;">🎉</span>
          <div>
            <h3 style="margin: 0; font-size: 16px; font-weight: 800; color: #ecfdf5; letter-spacing: -0.01em;">
              重大進展：所有程式與工程動作已全數完成！
            </h3>
            <p style="margin: 3px 0 0; font-size: 13px; color: #a7f3d0; line-height: 1.4;">
              研發代碼、伺服器架構、隨機配桌防弊與資安弱掃已全數通過驗收。<b>現階段全案唯一戰略核心：1. 申請 Domain 網域 ➔ 2. 雙平台送審核准（建洲主責，最晚一月底完成）➔ 3. 銜接 1/29 試營運封測！</b>
            </p>
          </div>
        </div>
        <div style="display:flex; gap:8px;">
          <span class="btn sm" style="background:#10b981; border-color:#059669; color:#fff; cursor:default; font-weight:700;">✅ 工程研發 100% 完工</span>
        </div>
      </div>
    </div>
    <!-- 全案指標與倒數卡片 -->
    <div class="card" style="margin-bottom: 16px;">
      <div class="card-header">
        <div>
          <h2 class="card-title">全案進度與健康度總覽</h2>
          <p class="card-desc">基準排程：試營運 T0 於 2027-01-29 啟動封測・正式上線於 2027-04-01</p>
        </div>
        <div style="text-align: right;">
          <span id="overallPctText" style="font-size: 20px; font-weight: 800; color: var(--txt);">0%</span>
          <div style="font-size: 11.5px; color: var(--mut);">全案已完成項數</div>
        </div>
      </div>
      
      <div class="kpi-grid">
        <div class="kpi-card">
          <span class="kpi-label">試營運 T0 倒數</span>
          <div class="kpi-val"><span id="cdTrialWorkdays">—</span> <span style="font-size:14px; font-weight:500;">工作天</span></div>
          <div class="kpi-sub">基準日：<b>2027-01-29（五）</b>・<span id="cdTrialClock" class="kpi-countdown">--:--:--</span></div>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">正式上線 M8 倒數</span>
          <div class="kpi-val"><span id="cdLaunchWorkdays">—</span> <span style="font-size:14px; font-weight:500;">工作天</span></div>
          <div class="kpi-sub">上線日：<b>2027-04-01（四）</b>・9 週試營運緩衝</div>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">全案進度統計</span>
          <div class="kpi-val" id="statsCounts">0／159</div>
          <div class="kpi-sub"><span id="statsDoing" style="color:#0284c7">0 進行中</span>・<span id="statsBlocked" style="color:var(--bad)">0 阻塞</span></div>
        </div>
        <div class="kpi-card">
          <span class="kpi-label">關鍵決策待定</span>
          <div class="kpi-val" id="statsQuestions">0／19</div>
          <div class="kpi-sub">Q1–Q19 決策簽核進行中</div>
        </div>
      </div>

      <!-- 10 大里程碑推進軸 -->
      <div style="margin-top: 16px;">
        <div style="font-size: 12.5px; font-weight: 700; color: var(--mut); margin-bottom: 8px;">🚩 關鍵里程碑推進軸（Milestones）</div>
        <div class="milestones-track" id="milestonesTrack"></div>
      </div>
    </div>

    <!-- 什麼是當責？核心指南橫幅 -->
    <div class="accountability-banner" style="margin-bottom: 16px;">
      <div class="ac-header">
        <h3 class="ac-title">💡 專案成功的第一原則：清楚劃分「當責 (A)」與「執行 (R)」</h3>
        <button class="btn sm ghost" style="color:#fff; border-color:rgba(255,255,255,0.3); background:transparent;" onclick="switchTab('governance')">查看完整 RACI 矩陣與防護建議 ›</button>
      </div>
      <div class="ac-grid">
        <div class="ac-box a">
          <span class="ac-tag">A 當責 (Accountable)</span>
          <h4>唯一承擔成敗者（只能有 1 人）</h4>
          <p>「成敗我全權負責，絕無藉口」。負責定案、把關與簽核，確保成果交付與驗收，不可多頭馬車。</p>
        </div>
        <div class="ac-box r">
          <span class="ac-tag">R 執行 (Responsible)</span>
          <h4>具體落實產出者（可多人協同）</h4>
          <p>「按時產出交付物」。負責動手撰寫企劃、撰寫代碼、執行風控測試與送審上架，向 A 提交驗收證據。</p>
        </div>
        <div class="ac-box b">
          <span class="ac-tag">B 備援 (Backup)</span>
          <h4>防單點崩潰的第一防線</h4>
          <p>「主責倒下我立即接替」。專案關鍵人員（如欣燁、建洲）遇突發狀況時，備援人員立即遞補，杜絕延宕。</p>
        </div>
      </div>
    </div>

    <!-- 當週行動聚焦行動中心 -->
    <div class="card" style="margin-bottom: 16px;">
      <div class="card-header">
        <div>
          <h2 class="card-title">🎯 當週當責聚焦行動中心（Weekly Accountability Center）</h2>
          <p class="card-desc">依週次提示當週當責人員應交付的工作包與驗收標準・請各 A 當責者務必於週五前落實驗收</p>
        </div>
        <div style="display:flex; gap:8px;">
          <button class="btn sm ghost" onclick="copyWeekReport()">📋 複製本週晨會摘要</button>
        </div>
      </div>

      <!-- 週次切換器 -->
      <div class="week-selector-bar" id="weekPills"></div>

      <!-- 當週資訊概覽 -->
      <div class="week-overview-strip" id="weekOverviewStrip"></div>

      <!-- 當週各當責人員工作包清單 (Group by A) -->
      <div class="accountable-groups" id="accountableGroups"></div>
    </div>

    <!-- 紅色卡點阻塞清單 -->
    <div class="blockers-box" id="blockersBox" style="margin-bottom: 16px; display: none;">
      <h3>🚨 紅色阻塞卡點（需立即介入排解）</h3>
      <div id="blockersList"></div>
    </div>

  </section>

  <!-- ==================== 頁籤 2：全案 WBS 檢核表 ==================== -->
  <section id="tab-checklist" class="tab-content" style="display: none;">
    <div class="card" style="margin-bottom: 12px;">
      <div class="card-header">
        <div>
          <h2 class="card-title">📋 全案細部檢核表（共 159 項・14 大章節）</h2>
          <p class="card-desc">每一項均標記一位 A 當責者與一位 R 執行者。標記「進行中」或「完成」時必須填妥目標日期與規劃時間。</p>
        </div>
        <div style="display:flex; gap:8px;">
          <button class="btn sm ghost" onclick="exportJSON()">💾 匯出 JSON</button>
          <button class="btn sm ghost" onclick="copyChecklistSummary()">📋 複製檢核摘要</button>
          <button class="btn sm ghost" style="color:var(--bad);" onclick="resetAllProgress()">🔄 重置進度</button>
        </div>
      </div>

      <!-- 工具篩選列 -->
      <div class="toolbar">
        <input id="clSearch" type="search" placeholder="🔍 搜尋編號、項目名稱、負責人、交付物…" oninput="filterChecklist()">
        <select id="clPerson" onchange="filterChecklist()">
          <option value="">👤 全部人員</option>
        </select>
        <select id="clStatus" onchange="filterChecklist()">
          <option value="">🔘 全部狀態</option>
          <option value="todo">未開始</option>
          <option value="doing">進行中</option>
          <option value="done">完成</option>
          <option value="blocked">阻塞 (NO-GO)</option>
          <option value="na">不適用</option>
        </select>
        <select id="clSection" onchange="filterChecklist()">
          <option value="">📂 全部章節</option>
        </select>
        <button class="btn sm ghost" onclick="clearChecklistFilter()">清除篩選</button>
      </div>
      
      <!-- 篩選結果狀態條 -->
      <div id="clFilterInfo" style="font-size:12px; color:var(--mut); margin: 8px 0; display:none;"></div>

      <!-- 檢核項目列表 (單行緊湊表格視圖) -->
      <div style="overflow-x:auto;">
        <table class="checklist-table" id="clTable">
          <thead>
            <tr>
              <th style="width:40px; text-align:center;">完成</th>
              <th style="width:70px;">編號</th>
              <th>檢核項目名稱與說明</th>
              <th style="width:110px;">章節分類</th>
              <th style="width:130px;">A 當責 ｜ R 執行</th>
              <th style="width:105px;">目標截止日</th>
              <th style="width:105px;">當前狀態</th>
              <th style="width:75px; text-align:center;">詳情</th>
            </tr>
          </thead>
          <tbody id="clTableBody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- ==================== 頁籤 3：什麼是當責？角色與治理 ==================== -->
  <section id="tab-governance" class="tab-content" style="display: none;">
    
    <!-- 當責文化深度說明 -->
    <div class="card" style="margin-bottom: 16px;">
      <h2 class="card-title">🛡️ 專案當責體系（RACI Framework）與執行守則</h2>
      <div style="line-height: 1.7; color: var(--txt); margin-top: 8px; font-size: 13.5px;">
        <p><b>為什麼我們堅持每項工作只能有 1 位「A 當責者」？</b><br>
        專案管理最致命的陷阱是「大家都在負責，結果沒人負責」。在鑫鬥陣試營運專案中：
        </p>
        <ul style="padding-left: 20px; margin: 6px 0;">
          <li><b>A 當責（Accountable，唯一主責）</b>：該項目的終極成敗由 A 一人扛起。A 不一定親手做，但必須親自定案標準、盯緊進度、向全案承諾如期驗收。</li>
          <li><b>R 執行（Responsible，執行交付）</b>：動手產出具體成果（規格書、代碼、審查包、話術庫）。R 產出後需交給 A 檢視通過。</li>
          <li><b>B 備援（Backup，遞補防線）</b>：主責者遇到病假或突發狀況時，B 必須隨時無縫接管，不允許「因為某人請假而導致專案停擺」。</li>
          <li><b>驗收閉環標準</b>：勾選「完成」前，必須在「驗收證據」欄填寫佐證（簽核公文、測試通過報告、送審截圖或核准信件），嚴禁口頭交付。</li>
        </ul>
      </div>


    </div>

    <!-- 16 位角色職責與負荷矩陣看板 -->
    <div class="card" style="margin-bottom: 16px;">
      <h2 class="card-title">👥 團隊角色職責矩陣（16 位角色當責與備援）</h2>
      <p class="card-desc">點擊任一角色卡可快速篩選該員的所有當責與執行工作包</p>
      <div class="roles-grid" id="rolesGrid" style="margin-top: 12px;"></div>
    </div>

    <!-- 關鍵決策 Q1–Q19 簽核板 -->
    <div class="card" style="margin-bottom: 16px;">
      <h2 class="card-title">📝 待確認關鍵決策（Q1–Q19 定案板）</h2>
      <p class="card-desc">修改後即時自動存入本機儲存空間・M0 決策凍結必須於 01-07 前全部定案簽核</p>
      <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 10px; margin-top: 12px;" id="questionsGrid"></div>
    </div>

    <!-- 四方簽核欄 -->
    <div class="card" style="margin-bottom: 16px;">
      <h2 class="card-title">✍️ Go / No-Go 四方主管簽核欄</h2>
      <p class="card-desc">試營運啟動前（01-28）必須完成四方主管簽名確認</p>
      <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; margin-top: 12px;" id="signsGrid"></div>
    </div>

    <!-- 修改紀錄審計 Log -->
    <div class="card">
      <h2 class="card-title">📜 操作歷史審計日誌（Audit Log）</h2>
      <p class="card-desc">最近 50 筆進度與欄位修改紀錄</p>
      <div id="auditLog" style="font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11.5px; color: var(--mut); max-height: 240px; overflow-y: auto; line-height: 1.6; margin-top: 8px;"></div>
    </div>

  </section>

  <!-- ==================== 頁籤 4：甘特時程表 ==================== -->
  <section id="tab-gantt" class="tab-content" style="display: none;">
    <div class="card" style="margin-bottom: 16px;">
      <div class="card-header">
        <div>
          <h2 class="card-title">📊 專案甘特時程表（Frappe Gantt）</h2>
          <p class="card-desc">包含 36 個 WBS 任務排程・例假日已排除：元旦 1/1、春節 2/4–2/10、228 補假 3/1、清明 4/5–4/6、每週六日</p>
        </div>
        <div style="display: flex; gap: 6px;">
          <button class="btn sm ghost" onclick="changeGanttMode('Day')">日檢視</button>
          <button class="btn sm ghost" onclick="changeGanttMode('Week')">週檢視</button>
          <button class="btn sm ghost" onclick="changeGanttMode('Month')">月檢視</button>
        </div>
      </div>
      <div class="gantt-wrap">
        <svg id="frappeGanttSvg"></svg>
      </div>
    </div>

    <!-- 原始 WBS 工作分解結構表 -->
    <div class="card" style="margin-bottom: 16px;">
      <h2 class="card-title">📑 全部 36 項 WBS 工作包清單</h2>
      <div style="overflow-x:auto; margin-top: 10px;">__WBS_TABLE_HTML__</div>
    </div>

    <!-- 個人 WBS 匯整 -->
    <div class="card">
      <h2 class="card-title">👤 個人責任交付清單（Personal WBS）</h2>
      <div style="margin-top: 10px;">__WBS_PERSONAL_HTML__</div>
    </div>
  </section>

</div>

<!-- 登入與身分切換 Modal -->
<div id="loginModal" class="modal-overlay" style="display: none;">
  <div class="modal-box">
    <div style="text-align: center; margin-bottom: 14px;">
      <h3 style="margin: 0; font-size: 17px; font-weight: 700;">選擇身分或登入平台</h3>
      <p style="margin: 4px 0 0; font-size: 12.5px; color: var(--mut);">切換身分後，平台將自動高亮您擔任 A 當責或 R 執行的項目</p>
    </div>
    
    <div style="display: flex; flex-direction: column; gap: 8px; margin-bottom: 16px;">
      <label style="font-size: 12px; font-weight: 600; color: var(--mut);">快速切換主要人員：</label>
      <div style="display: flex; flex-wrap: wrap; gap: 6px;">
        <button class="btn sm ghost" onclick="quickLogin('Howard')">Howard</button>
        <button class="btn sm ghost" onclick="quickLogin('欣燁')">欣燁</button>
        <button class="btn sm ghost" onclick="quickLogin('建洲')">建洲</button>
        <button class="btn sm ghost" onclick="quickLogin('柏凱')">柏凱</button>
        <button class="btn sm ghost" onclick="quickLogin('元翔')">元翔</button>
        <button class="btn sm ghost" onclick="quickLogin('晉杰')">晉杰</button>
        <button class="btn sm ghost" onclick="quickLogin('修哥')">修哥</button>
      </div>
    </div>

    <div style="border-top: 1px solid var(--line); padding-top: 12px;">
      <label style="font-size: 12px; font-weight: 600; color: var(--mut); display: block; margin-bottom: 4px;">自訂使用者名稱：</label>
      <input id="customUserInput" type="text" placeholder="請輸入姓名（如：Howard）" style="width:100%; padding: 8px 10px; border: 1px solid var(--line-strong); border-radius: var(--radius-sm); font-size: 13px;">
      <div style="display: flex; gap: 8px; margin-top: 12px;">
        <button class="btn" style="flex:1;" onclick="applyCustomLogin()">確定切換</button>
        <button class="btn ghost" style="flex:1;" onclick="closeLogin()">取消</button>
      </div>
    </div>
  </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/frappe-gantt/dist/frappe-gantt.umd.js"></script>
<script>
/**
 * 鑫鬥陣試營運當責平台 - 前端核心業務邏輯
 */
const DATA = __DATA_JSON__;
const GANTT_TASKS = __GANTT_TASKS_JSON__;
const STORAGE_KEY = "xindouzhen-trial-checklist-v1";

// 狀態載入
let state = {
  items: {},
  wbsStatus: {},
  answers: {},
  log: [],
  currentUser: ""
};

try {
  const saved = localStorage.getItem(STORAGE_KEY);
  if (saved) {
    const parsed = JSON.parse(saved);
    state.items = parsed.items || {};
    state.wbsStatus = parsed.wbsStatus || {};
    state.answers = parsed.answers || {};
    state.log = parsed.log || [];
    state.currentUser = state.answers.loginUser || "";
  }
} catch (e) {
  console.warn("Storage load error:", e);
}

// 預填規劃時間與目標日期
const SECTION_PLAN = {
  A: ["2027-01-15", "1/5–1/15，法遵定版"],
  B: ["2027-01-15", "1/5–1/15，帳號申請並行"],
  C: ["2027-01-22", "1/12–1/22，凍結前每日站會"],
  D: ["2027-01-22", "1/12–1/22，壓測排 1/20–1/22"],
  E: ["2027-01-24", "1/15–1/24，規則定版後演練"],
  F: ["2027-01-24", "1/15–1/24，沙盒先行"],
  G: ["2027-01-24", "1/15–1/24，話術定版＋排班"],
  H: ["2027-01-28", "1/15 培訓、1/22 演練、1/26 考核"],
  I: ["2027-01-29", "1/29 T0 上線，首週每日戰情會"],
  J: ["2027-03-01", "2 月清理、3/1 起分批發送"],
  K: ["2027-01-29", "雙平台送審核准現正進行中，負責人建洲，最晚一月底前完成核准"],
  L: ["2027-01-28", "1/26–1/28 演練＋四方簽核"],
  M: ["2027-01-20", "企劃書 1/10、行銷案 1/15 簽核"],
  N: ["2027-01-24", "1/20 前指定備援並交接"]
};

// 所有程式與工程動作現今已全數完成
const COMPLETED_ENGINEERING_WBS = new Set([
  "3.3", "4.1", "4.2", "4.3", "4.4", "4.5", "4.6", "4.7", "4.8", "4.9", "7.4"
]);

// 預先設定已完成的工程項目
COMPLETED_ENGINEERING_WBS.forEach(code => {
  if (!state.wbsStatus[code]) {
    state.wbsStatus[code] = {
      status: "done",
      evidence: "工程完工：程式代碼、架構驗證與演練已全數完成通過",
      note: "現今程式與工程動作已100%全數結案"
    };
  }
});

// 細部檢核表中屬於工程技術類的項目 (Section C, D, E 及特定技術項目)
const COMPLETED_ENG_SECTIONS = new Set(["C", "D", "E"]);

DATA.items.forEach(i => {
  const isEng = COMPLETED_ENG_SECTIONS.has(i.section) || ["A5", "B3_tech"].includes(i.id);
  if (isEng && !state.items[i.id]) {
    state.items[i.id] = {
      status: "done",
      owner: getRoleByKey(i.r).name,
      evidence: "工程完工：程式代碼與技術架構已全數交付驗收",
      due: "2026-12-31",
      planned: "已完工",
      prefilled: "工程完工結案"
    };
  }
});

DATA.items.forEach(i => {
  const cur = state.items[i.id] || {};
  const pl = SECTION_PLAN[i.section];
  if (pl && !cur.due && !cur.planned) {
    state.items[i.id] = {
      status: "todo",
      owner: "",
      evidence: "",
      ...cur,
      due: pl[0],
      planned: pl[1],
      prefilled: "預填基準"
    };
  }
});

// 國定假日基準 (2027)
const HOLIDAYS = new Set([
  "2027-01-01", "2027-02-04", "2027-02-05", "2027-02-08",
  "2027-02-09", "2027-02-10", "2027-03-01", "2027-04-05", "2027-04-06"
]);

function calcWorkdaysTo(targetDateStr) {
  const target = new Date(targetDateStr + "T00:00:00+08:00");
  let d = new Date();
  d = new Date(d.getFullYear(), d.getMonth(), d.getDate());
  let count = 0;
  while (d < target) {
    d.setDate(d.getDate() + 1);
    const day = d.getDay();
    const iso = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
    if (day !== 0 && day !== 6 && !HOLIDAYS.has(iso)) {
      count++;
    }
  }
  return count;
}

function saveState() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  } catch (e) {
    console.error("Local storage error", e);
  }
}

function getRoleByKey(key) {
  return DATA.roles.find(r => r.key === key) || { name: key, label: key, backup: "無" };
}

function getItemState(id) {
  return state.items[id] || { status: "todo", owner: "", evidence: "", due: "", planned: "" };
}

function getWbsState(wbsCode) {
  return state.wbsStatus[wbsCode] || { status: "todo", evidence: "", note: "" };
}

// 倒數計時即時刷新
function initCountdowns() {
  function tick() {
    const tWorkdays = calcWorkdaysTo("2027-01-29");
    const lWorkdays = calcWorkdaysTo("2027-04-01");
    
    document.getElementById("cdTrialWorkdays").textContent = tWorkdays;
    document.getElementById("cdLaunchWorkdays").textContent = lWorkdays;
    
    const now = new Date();
    const endOfDay = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);
    const secLeft = Math.max(0, Math.floor((endOfDay - now) / 1000));
    const h = String(Math.floor(secLeft / 3600)).padStart(2, "0");
    const m = String(Math.floor((secLeft % 3600) / 60)).padStart(2, "0");
    const s = String(secLeft % 60).padStart(2, "0");
    document.getElementById("cdTrialClock").textContent = `${h}:${m}:${s}`;
  }
  tick();
  setInterval(tick, 1000);
}

// 渲染里程碑軸
function renderMilestones() {
  const container = document.getElementById("milestonesTrack");
  const nowStr = "2027-01-04"; // 專案起始基準
  
  container.innerHTML = DATA.milestones.map((m, idx) => {
    let cls = "";
    if (m.id === "M0") cls = "current";
    return `
      <div class="ms-node ${cls}" title="${m.desc}">
        <span class="ms-code">${m.id}</span>
        <div class="ms-name">${m.name}</div>
        <div class="ms-date">${m.date.slice(5)}</div>
      </div>
    `;
  }).join("");
}

// 判斷當前所在週次
let selectedWeekId = "W1";
function getCurrentWeekId() {
  const now = new Date();
  const todayIso = now.getFullYear() + "-" + String(now.getMonth() + 1).padStart(2, "0") + "-" + String(now.getDate()).padStart(2, "0");
  for (const w of DATA.weeks) {
    if (todayIso >= w.start && todayIso <= w.end) {
      return w.id;
    }
  }
  return "W1"; // 預設 W1
}

// 渲染當週行動中心
function renderWeeklyCenter() {
  const currentWeek = getCurrentWeekId();
  if (!selectedWeekId) selectedWeekId = currentWeek;

  // 渲染週次切換 Pills
  const pillsBox = document.getElementById("weekPills");
  pillsBox.innerHTML = DATA.weeks.map(w => {
    const isAct = w.id === selectedWeekId ? "active" : "";
    const isNow = w.id === currentWeek ? "now-marker" : "";
    return `<button class="week-pill ${isAct} ${isNow}" onclick="selectWeek('${w.id}')"><b>${w.id}</b> <span>${w.topic}</span> <span style="font-size:11px; opacity:0.75;">(${w.badge})</span></button>`;
  }).join("");

  const curW = DATA.weeks.find(w => w.id === selectedWeekId) || DATA.weeks[0];

  // 篩選出該週的所有 WBS 任務
  // 判定重疊：max(wbs.start, week.start) <= min(wbs.end, week.end)
  const weekTasks = DATA.wbs.filter(t => {
    return (t.start <= curW.end) && (t.end >= curW.start);
  });

  const dueTotal = weekTasks.filter(t => t.end >= curW.start && t.end <= curW.end).length;
  const doneTotal = weekTasks.filter(t => getWbsState(t.wbs).status === "done").length;

  // 渲染當週資訊概覽
  const overviewBox = document.getElementById("weekOverviewStrip");
  overviewBox.innerHTML = `
    <div class="wos-info">
      <b>${curW.name}｜${curW.range}（${curW.days}）</b>
      <div class="wos-meta">🚩 里程碑：<b style="color:var(--gold);">${curW.milestone}</b> ｜ 前置依賴：${curW.dep}</div>
      <div class="wos-meta" style="margin-top:4px;">📌 核心交付目標：<b>${curW.focus}</b></div>
    </div>
    <div style="text-align:right;">
      <div style="font-size:13px; font-weight:700; color:var(--txt);">本週工作包：${weekTasks.length} 項（${dueTotal} 項截止）</div>
      <div style="font-size:12px; color:var(--ok); font-weight:600; margin-top:2px;">已驗收完成：${doneTotal}／${weekTasks.length}</div>
    </div>
  `;

  // 按 A 當責者分組
  const groupedByA = {};
  weekTasks.forEach(t => {
    if (!groupedByA[t.a]) groupedByA[t.a] = [];
    groupedByA[t.a].push(t);
  });

  const agBox = document.getElementById("accountableGroups");
  if (!weekTasks.length) {
    agBox.innerHTML = `<div class="card" style="text-align:center; color:var(--mut); padding:24px;">本週無直接排定之 WBS 工作包。</div>`;
    return;
  }

  // 渲染每個 A 當責者分組卡片
  agBox.innerHTML = Object.keys(groupedByA).map(owner => {
    const tasks = groupedByA[owner];
    const dueTasks = tasks.filter(t => (t.end >= curW.start && t.end <= curW.end));
    const ongoingTasks = tasks.filter(t => !(t.end >= curW.start && t.end <= curW.end));
    const isCurrentUser = state.currentUser && state.currentUser.includes(owner);
    
    const renderRow = (t, isDue) => {
      const ws = getWbsState(t.wbs);
      const isDone = ws.status === "done";
      return `
        <div class="task-row ${isDone ? 'done-row' : ''} ${isDue ? 'task-row-due' : ''}">
          <div class="task-main">
            <input type="checkbox" class="task-checkbox" ${isDone ? 'checked' : ''} onchange="toggleWbsDone('${t.wbs}', this.checked)">
            <div class="task-content">
              <div>
                ${isDue ? '<span class="task-badge-due">🔥 本週截止交付</span>' : '<span class="task-badge-ongoing">⚡ 跨週推進中</span>'}
                <span class="task-code">WBS ${t.wbs}</span>
                <span class="task-title">${t.task}</span>
              </div>
              <div style="margin:4px 0;">
                <span class="task-deliverable">📦 驗收交付物：${t.deliverable}</span>
              </div>
              <div class="task-meta">
                <span>👤 A 當責：<b>${t.a}</b></span>
                <span>🛠️ R 執行：<b>${t.r}</b></span>
                <span>📅 起訖：${t.start.slice(5)} ～ ${t.end.slice(5)}（${t.days}天）</span>
                <span class="task-actions">
                  <select class="status-select ${ws.status}" onchange="changeWbsStatus('${t.wbs}', this.value)">
                    <option value="todo" ${ws.status === 'todo' ? 'selected' : ''}>未開始</option>
                    <option value="doing" ${ws.status === 'doing' ? 'selected' : ''}>進行中</option>
                    <option value="done" ${ws.status === 'done' ? 'selected' : ''}>完成</option>
                    <option value="blocked" ${ws.status === 'blocked' ? 'selected' : ''}>阻塞 (NO-GO)</option>
                  </select>
                </span>
              </div>
              <details class="task-details" style="margin-top:6px;">
                <summary style="cursor:pointer; color:var(--mut); font-weight:600;">填寫驗收證據與備註 ›</summary>
                <div class="task-form-grid">
                  <label>驗收證據（文件／報告／簽核單URL）
                    <input type="text" value="${esc(ws.evidence || '')}" placeholder="輸入驗收證明..." oninput="updateWbsField('${t.wbs}', 'evidence', this.value)">
                  </label>
                  <label>當責者備註說明
                    <input type="text" value="${esc(ws.note || '')}" placeholder="填寫當前進度或卡點..." oninput="updateWbsField('${t.wbs}', 'note', this.value)">
                  </label>
                </div>
              </details>
            </div>
          </div>
        </div>
      `;
    };

    return `
      <div class="ag-card ${isCurrentUser ? 'current-user-card' : ''}">
        <div class="ag-header">
          <div class="ag-owner">
            <span class="ag-owner-badge">A 當責</span>
            <span>${owner}</span>
            ${isCurrentUser ? '<span style="font-size:11.5px; background:var(--gold); color:#fff; padding:1px 6px; border-radius:4px;">★ 我的當責工作包</span>' : ''}
          </div>
          <div class="ag-counts">本週工作包：<b>${tasks.length}</b> 項（<b>${dueTasks.length}</b> 項本週截止交付）</div>
        </div>
        <div class="task-list">
          ${dueTasks.map(t => renderRow(t, true)).join("")}
          ${ongoingTasks.map(t => renderRow(t, false)).join("")}
        </div>
      </div>
    `;
  }).join("");
}

function selectWeek(wId) {
  selectedWeekId = wId;
  renderWeeklyCenter();
}

function toggleWbsDone(wbsCode, isChecked) {
  const cur = getWbsState(wbsCode);
  cur.status = isChecked ? "done" : "todo";
  state.wbsStatus[wbsCode] = cur;
  logAudit(`WBS ${wbsCode}`, "狀態", isChecked ? "完成" : "未開始");
  saveState();
  renderWeeklyCenter();
  updateGlobalStats();
}

function changeWbsStatus(wbsCode, st) {
  const cur = getWbsState(wbsCode);
  const old = cur.status;
  cur.status = st;
  state.wbsStatus[wbsCode] = cur;
  logAudit(`WBS ${wbsCode}`, "狀態", `${old} → ${st}`);
  saveState();
  renderWeeklyCenter();
  updateGlobalStats();
}

function updateWbsField(wbsCode, field, val) {
  const cur = getWbsState(wbsCode);
  cur[field] = val;
  state.wbsStatus[wbsCode] = cur;
  saveState();
}

// 刷新全案指標與健康度
function updateGlobalStats() {
  const total = DATA.items.length;
  let doneCount = 0;
  let doingCount = 0;
  let blockedItems = [];

  // 所有程式與工程動作現今已全數完成
const COMPLETED_ENGINEERING_WBS = new Set([
  "3.3", "4.1", "4.2", "4.3", "4.4", "4.5", "4.6", "4.7", "4.8", "4.9", "7.4"
]);

// 預先設定已完成的工程項目
COMPLETED_ENGINEERING_WBS.forEach(code => {
  if (!state.wbsStatus[code]) {
    state.wbsStatus[code] = {
      status: "done",
      evidence: "工程完工：程式代碼、架構驗證與演練已全數完成通過",
      note: "現今程式與工程動作已100%全數結案"
    };
  }
});

// 細部檢核表中屬於工程技術類的項目 (Section C, D, E 及特定技術項目)
const COMPLETED_ENG_SECTIONS = new Set(["C", "D", "E"]);

DATA.items.forEach(i => {
  const isEng = COMPLETED_ENG_SECTIONS.has(i.section) || ["A5", "B3_tech"].includes(i.id);
  if (isEng && !state.items[i.id]) {
    state.items[i.id] = {
      status: "done",
      owner: getRoleByKey(i.r).name,
      evidence: "工程完工：程式代碼與技術架構已全數交付驗收",
      due: "2026-12-31",
      planned: "已完工",
      prefilled: "工程完工結案"
    };
  }
});

DATA.items.forEach(i => {
    const s = getItemState(i.id).status;
    if (s === "done" || s === "na") doneCount++;
    else if (s === "doing") doingCount++;
    else if (s === "blocked") blockedItems.push(i);
  });

  // 也檢查 WBS status
  Object.keys(state.wbsStatus).forEach(code => {
    if (state.wbsStatus[code].status === "blocked") {
      const task = DATA.wbs.find(t => t.wbs === code);
      if (task && !blockedItems.some(b => b.id === code)) {
        blockedItems.push({ id: `WBS ${task.wbs}`, title: task.task, a: task.a });
      }
    }
  });

  const pct = Math.round((doneCount / total) * 100);
  document.getElementById("overallPctText").textContent = pct + "%";
  document.getElementById("statsCounts").textContent = `${doneCount}／${total}`;
  document.getElementById("statsDoing").textContent = `${doingCount} 進行中`;
  document.getElementById("statsBlocked").textContent = `${blockedItems.length} 阻塞`;

  // 待確認問題
  const answeredQ = Object.keys(state.answers).filter(k => k.startsWith("Q") && state.answers[k]).length;
  document.getElementById("statsQuestions").textContent = `${DATA.questions.length - answeredQ}／${DATA.questions.length}`;

  // 健康度燈號
  const badge = document.getElementById("healthLightBadge");
  if (blockedItems.length > 0) {
    badge.textContent = `🔴 紅燈（${blockedItems.length} 項阻塞）`;
    badge.style.color = "var(--bad)";
    badge.style.background = "var(--bad-bg)";
    badge.style.borderColor = "#fca5a5";
  } else if (pct < 100) {
    badge.textContent = `🟡 黃燈推進中（${pct}%）`;
    badge.style.color = "var(--gold)";
    badge.style.background = "var(--gold-bg)";
    badge.style.borderColor = "#fde68a";
  } else {
    badge.textContent = `🟢 綠燈（全案就緒）`;
    badge.style.color = "var(--ok)";
    badge.style.background = "var(--ok-bg)";
    badge.style.borderColor = "#86efac";
  }

  // 渲染卡點區塊
  const bBox = document.getElementById("blockersBox");
  const bList = document.getElementById("blockersList");
  if (blockedItems.length > 0) {
    bBox.style.display = "block";
    bList.innerHTML = blockedItems.map(item => `
      <div style="font-size:13px; color:var(--bad); margin-top:6px; display:flex; align-items:center; gap:8px;">
        <span>⛔ <b>${item.id}</b> ${item.title}</span>
        <span class="badge" style="background:#dc2626; color:#fff; font-size:11px; padding:1px 6px; border-radius:4px;">當責：${item.a}</span>
      </div>
    `).join("");
  } else {
    bBox.style.display = "none";
  }
}

// 渲染檢核表
function renderChecklist() {
  const tbody = document.getElementById("clTableBody");
  const q = document.getElementById("clSearch").value.trim().toLowerCase();
  const person = document.getElementById("clPerson").value;
  const st = document.getElementById("clStatus").value;
  const sec = document.getElementById("clSection").value;

  const filtered = DATA.items.filter(i => {
    const s = getItemState(i.id);
    const aRole = getRoleByKey(i.a);
    const rRole = getRoleByKey(i.r);
    
    if (person && aRole.name !== person && rRole.name !== person) return false;
    if (st && s.status !== st) return false;
    if (sec && i.section !== sec) return false;
    if (q) {
      const match = (i.id + i.title + aRole.name + rRole.name).toLowerCase();
      if (!match.includes(q)) return false;
    }
    return true;
  });

  const filterInfo = document.getElementById("clFilterInfo");
  if (person || st || sec || q) {
    filterInfo.style.display = "block";
    filterInfo.textContent = `篩選中：符合條件共 ${filtered.length}／${DATA.items.length} 項`;
  } else {
    filterInfo.style.display = "none";
  }

  if (!filtered.length) {
    tbody.innerHTML = `<tr><td colspan="8" style="text-align:center; color:var(--mut); padding:24px;">無符合條件的檢核項目</td></tr>`;
    return;
  }

  tbody.innerHTML = filtered.map(i => {
    const s = getItemState(i.id);
    const aRole = getRoleByKey(i.a);
    const rRole = getRoleByKey(i.r);
    const isDone = s.status === "done" || s.status === "na";

    return `
      <tr class="${isDone ? 'row-done' : ''}">
        <td style="text-align:center;">
          <input type="checkbox" ${isDone ? 'checked' : ''} onchange="toggleChecklistDone('${i.id}', this.checked)">
        </td>
        <td style="font-weight:700; color:var(--mut);">${i.id}</td>
        <td>
          <div class="cl-title" style="font-weight:600;">${esc(i.title)}</div>
          ${s.evidence ? `<div style="font-size:11.5px; color:#0284c7; margin-top:2px;">證據：${esc(s.evidence)}</div>` : ''}
        </td>
        <td><span class="badge" style="background:var(--line); font-size:11.5px; padding:2px 6px; border-radius:4px;">${i.section} 章</span></td>
        <td>
          <div style="font-size:12px;"><b>A:</b> ${aRole.name}</div>
          <div style="font-size:11.5px; color:var(--mut);"><b>R:</b> ${rRole.name}</div>
        </td>
        <td style="font-size:12px;">${s.due || '未填'}</td>
        <td>
          <select class="status-select ${s.status}" onchange="changeChecklistStatus('${i.id}', this.value)">
            <option value="todo" ${s.status === 'todo' ? 'selected' : ''}>未開始</option>
            <option value="doing" ${s.status === 'doing' ? 'selected' : ''}>進行中</option>
            <option value="done" ${s.status === 'done' ? 'selected' : ''}>完成</option>
            <option value="blocked" ${s.status === 'blocked' ? 'selected' : ''}>阻塞</option>
            <option value="na" ${s.status === 'na' ? 'selected' : ''}>不適用</option>
          </select>
        </td>
        <td style="text-align:center;">
          <button class="btn sm ghost" onclick="openDetails('${i.id}')">詳情</button>
        </td>
      </tr>
      <tr id="details-${i.id}" style="display:none; background:#f8fafc;">
        <td colspan="8" style="padding:12px 16px;">
          <div class="task-form-grid">
            <label>目標截止日期 <span style="color:var(--bad)">*</span>
              <input type="date" value="${s.due}" onchange="updateItemField('${i.id}', 'due', this.value)">
            </label>
            <label>規劃工時／時間 <span style="color:var(--bad)">*</span>
              <input type="text" value="${esc(s.planned || '')}" placeholder="例：3 天／8 小時" onchange="updateItemField('${i.id}', 'planned', this.value)">
            </label>
            <label>驗收證據（文件連結／簽核單號）
              <input type="text" value="${esc(s.evidence || '')}" placeholder="輸入驗收佐證資料..." onchange="updateItemField('${i.id}', 'evidence', this.value)">
            </label>
            <label>實際執行負責人
              <input type="text" value="${esc(s.owner || '')}" placeholder="${rRole.name}" onchange="updateItemField('${i.id}', 'owner', this.value)">
            </label>
          </div>
        </td>
      </tr>
    `;
  }).join("");
}

function openDetails(id) {
  const row = document.getElementById("details-" + id);
  if (row) {
    row.style.display = row.style.display === "none" ? "table-row" : "none";
  }
}

function toggleChecklistDone(id, isChecked) {
  const s = getItemState(id);
  if (isChecked && (!s.due || !s.planned)) {
    alert("負責人填寫時必須填「目標日期」與「規劃時間」，填好才能標記完成。請點擊「詳情」填妥。");
    openDetails(id);
    renderChecklist();
    return;
  }
  s.status = isChecked ? "done" : "todo";
  state.items[id] = s;
  logAudit(id, "狀態", isChecked ? "完成" : "未開始");
  saveState();
  renderChecklist();
  updateGlobalStats();
}

function changeChecklistStatus(id, newStatus) {
  const s = getItemState(id);
  if ((newStatus === "doing" || newStatus === "done") && (!s.due || !s.planned)) {
    alert("負責人填寫時必須填「目標日期」與「規劃時間」，填好才能標記進行中／完成。請點擊「詳情」填妥。");
    openDetails(id);
    renderChecklist();
    return;
  }
  const old = s.status;
  s.status = newStatus;
  state.items[id] = s;
  logAudit(id, "狀態", `${old} → ${newStatus}`);
  saveState();
  renderChecklist();
  updateGlobalStats();
}

function updateItemField(id, field, val) {
  const s = getItemState(id);
  s[field] = val;
  state.items[id] = s;
  saveState();
  logAudit(id, field, val);
}

function filterChecklist() {
  renderChecklist();
}

function clearChecklistFilter() {
  document.getElementById("clSearch").value = "";
  document.getElementById("clPerson").value = "";
  document.getElementById("clStatus").value = "";
  document.getElementById("clSection").value = "";
  renderChecklist();
}

// 渲染角色矩陣 (RACI 看板)
function renderRolesGrid() {
  const grid = document.getElementById("rolesGrid");
  grid.innerHTML = DATA.roles.map(r => {
    const aCount = DATA.wbs.filter(t => t.a === r.name).length;
    const rCount = DATA.wbs.filter(t => t.r.includes(r.name)).length;
    const isOverload = false;
    
    return `
      <div class="role-card ${isOverload ? 'warning-load' : ''}">
        <div>
          <div class="role-name">${r.name}</div>
          <div class="role-role">${r.label}</div>
          <div class="role-badges">
            <span class="badge-a" title="擔任 A 當責者之 WBS 數量">A 當責：${aCount}</span>
            <span class="badge-r" title="擔任 R 執行者之 WBS 數量">R 執行：${rCount}</span>
          </div>
          <div class="role-backup">備援伙伴：<b>${r.backup}</b></div>
          
        </div>
        <div style="margin-top:10px;">
          <button class="btn sm ghost" style="width:100%;" onclick="filterByPerson('${r.name}')">檢視此人任務</button>
        </div>
      </div>
    `;
  }).join("");
}

function filterByPerson(name) {
  switchTab("checklist");
  document.getElementById("clPerson").value = name;
  filterChecklist();
}

// 渲染 Q1–Q19 表單
function renderQuestions() {
  const box = document.getElementById("questionsGrid");
  box.innerHTML = DATA.questions.map(q => {
    const val = state.answers[q.id] !== undefined ? state.answers[q.id] : q.preset;
    return `
      <div style="background:var(--card-subtle); border:1px solid var(--line); border-radius:var(--radius-sm); padding:10px 12px;">
        <label style="font-size:12.5px; font-weight:700; color:var(--txt); display:block; margin-bottom:4px;">
          ${q.id} ${q.label}
        </label>
        <input type="text" value="${esc(val)}" style="width:100%; padding:6px 8px; border:1px solid var(--line-strong); border-radius:4px; font-size:12.5px;" oninput="saveQuestionAnswer('${q.id}', this.value)">
      </div>
    `;
  }).join("");
}

function saveQuestionAnswer(qId, val) {
  state.answers[qId] = val;
  saveState();
  updateGlobalStats();
}

// 渲染簽核欄
function renderSigns() {
  const box = document.getElementById("signsGrid");
  const signers = [
    { key: "sign_howard_ceo", label: "Howard（決策拍板簽核）" },
    { key: "sign_howard_legal", label: "Howard（法遵風險簽核）" },
    { key: "sign_xinye", label: "欣燁（產品營運當責簽核）" },
    { key: "sign_jianzhou", label: "建洲（金流財務上架簽核）" }
  ];
  
  box.innerHTML = signers.map(s => {
    const val = state.answers[s.key] || "";
    return `
      <div style="background:var(--card-subtle); border:1px solid var(--line); border-radius:var(--radius-sm); padding:12px;">
        <div style="font-weight:700; font-size:13px; margin-bottom:6px;">${s.label}</div>
        <input type="text" value="${esc(val)}" placeholder="請輸入姓名與日期（如：Howard 2027-01-28）" style="width:100%; padding:6px 8px; border:1px solid var(--line-strong); border-radius:4px; font-size:12.5px;" oninput="saveQuestionAnswer('${s.key}', this.value)">
      </div>
    `;
  }).join("");
}

// 審計記錄
function logAudit(item, field, change) {
  const record = {
    at: new Date().toISOString(),
    by: state.currentUser || "系統操作",
    item: item,
    field: field,
    change: change
  };
  state.log.unshift(record);
  state.log = state.log.slice(0, 100);
  renderAuditLog();
}

function renderAuditLog() {
  const el = document.getElementById("auditLog");
  if (!state.log.length) {
    el.innerHTML = "尚無修改紀錄";
    return;
  }
  el.innerHTML = state.log.slice(0, 30).map(l => {
    const time = l.at.slice(5, 16).replace("T", " ");
    return `<div>[${time}] <b>${esc(l.by)}</b> - ${esc(l.item)}（${esc(l.field)}）：${esc(l.change)}</div>`;
  }).join("");
}

// 複製本週晨會通報文字
function copyWeekReport() {
  const curW = DATA.weeks.find(w => w.id === selectedWeekId) || DATA.weeks[0];
  const weekTasks = DATA.wbs.filter(t => (t.start <= curW.end) && (t.end >= curW.start));
  
  const grouped = {};
  weekTasks.forEach(t => {
    if (!grouped[t.a]) grouped[t.a] = [];
    grouped[t.a].push(t);
  });

  const lines = [
    `📢【鑫鬥陣試營運當責平台｜${curW.name} 當責週會通報】`,
    `📅 週期：${curW.range}（${curW.days}）`,
    `🚩 本週里程碑：${curW.milestone}`,
    `📌 核心目標：${curW.focus}`,
    `──────────────────────`
  ];

  Object.keys(grouped).forEach(owner => {
    const tasks = grouped[owner];
    lines.push(`\n👤 ${owner} 當責（共 ${tasks.length} 項工作包）：`);
    tasks.forEach(t => {
      const isDue = (t.end >= curW.start && t.end <= curW.end);
      const ws = getWbsState(t.wbs);
      const stMap = { todo: "未開始", doing: "進行中", done: "✅ 完成", blocked: "⛔ 阻塞" };
      const flag = isDue ? "[本週截止]" : "[推進中]";
      lines.push(`  ・${flag} WBS ${t.wbs} ${t.task} (${t.end.slice(5)}止) ｜ 狀態：${stMap[ws.status] || ws.status}`);
      lines.push(`     └ 交付物：${t.deliverable}（R: ${t.r}）`);
    });
  });

  lines.push(`\n──────────────────────`);
  lines.push(`🔗 平台網址：https://howardliao.github.io/xindouzhen-trial-platform/`);
  
  const fullText = lines.join("\n");
  navigator.clipboard.writeText(fullText).then(() => {
    alert("已複製「當週當責晨會通報」到剪貼簿！可直接貼至 LINE、專案群組或開會報告。");
  }).catch(() => {
    prompt("請按 Ctrl+C / Cmd+C 複製以下內容：", fullText);
  });
}

// 複製檢核表摘要
function copyChecklistSummary() {
  const doneCount = DATA.items.filter(i => ["done", "na"].includes(getItemState(i.id).status)).length;
  const text = `【鑫鬥陣試營運進度摘要】全案進度：${doneCount}／${DATA.items.length}（${Math.round(doneCount/DATA.items.length*100)}%）`;
  navigator.clipboard.writeText(text).then(() => alert("已複製進度摘要！"));
}

// 匯出 JSON 備份
function exportJSON() {
  const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `xindouzhen-progress-${new Date().toISOString().slice(0,10)}.json`;
  a.click();
  URL.revokeObjectURL(url);
}

// 重置進度
function resetAllProgress() {
  if (confirm("確定要重置所有填寫進度與簽核嗎？（此動作無法復原）")) {
    state.items = {};
    state.wbsStatus = {};
    state.answers = {};
    saveState();
    location.reload();
  }
}

// 簡報投影模式切換
function togglePresentation() {
  document.body.classList.toggle("presentation-mode");
  const isPres = document.body.classList.contains("presentation-mode");
  document.getElementById("presentToggleBtn").textContent = isPres ? "退出簡報模式" : "📺 會議模式";
}

// 身分切換與登入
function openLogin() {
  document.getElementById("loginModal").style.display = "flex";
}
function closeLogin() {
  document.getElementById("loginModal").style.display = "none";
}
function quickLogin(name) {
  state.currentUser = name;
  state.answers.loginUser = name;
  saveState();
  updateUserBtn();
  closeLogin();
  renderWeeklyCenter();
}
function applyCustomLogin() {
  const name = document.getElementById("customUserInput").value.trim();
  if (name) {
    quickLogin(name);
  }
}
function updateUserBtn() {
  const btn = document.getElementById("userBtn");
  btn.textContent = state.currentUser ? `已切換：${state.currentUser}` : "👤 登入／切換身分";
}

// 頁籤切換
function switchTab(tabId) {
  document.querySelectorAll(".tab-content").forEach(el => el.style.display = "none");
  document.querySelectorAll(".tab-btn").forEach(el => el.classList.remove("active"));
  
  const target = document.getElementById("tab-" + tabId);
  if (target) target.style.display = "block";
  
  const btn = document.querySelector(`.tab-btn[data-tab="${tabId}"]`);
  if (btn) btn.classList.add("active");
  
  if (tabId === "gantt") {
    setTimeout(initFrappeGantt, 50);
  }
  window.scrollTo({ top: 0, behavior: "smooth" });
}

// Frappe Gantt 初始化
let frappeGanttInstance = null;
function initFrappeGantt() {
  if (frappeGanttInstance || typeof Gantt === "undefined") return;
  try {
    frappeGanttInstance = new Gantt("#frappeGanttSvg", GANTT_TASKS, {
      view_mode: "Month",
      language: "zh",
      bar_height: 20,
      padding: 12,
      column_width: 85,
      custom_popup_html: function(task) {
        return `
          <div style="padding:10px; font-size:12.5px; max-width:300px;">
            <b>${task.name}</b><br>
            時程：${task._start.toISOString().slice(0, 10)} ～ ${task._end.toISOString().slice(0, 10)}<br>
            <span style="color:#666;">點開檢核表對應工作包查看驗收交付標準。</span>
          </div>
        `;
      }
    });
  } catch (e) {
    console.warn("Gantt init error:", e);
  }
}
function changeGanttMode(mode) {
  initFrappeGantt();
  if (frappeGanttInstance) {
    frappeGanttInstance.change_view_mode(mode);
  }
}

// 工具輔助
function esc(str) {
  return String(str || "").replace(/[&<>"']/g, c => {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
  });
}

// 初始化啟動
window.addEventListener("DOMContentLoaded", () => {
  initCountdowns();
  renderMilestones();
  renderWeeklyCenter();
  updateGlobalStats();
  updateUserBtn();
  
  // 初始化下拉選單
  const personSelect = document.getElementById("clPerson");
  const uniqueNames = [...new Set(DATA.roles.map(r => r.name))];
  uniqueNames.forEach(n => {
    personSelect.innerHTML += `<option value="${n}">${n}</option>`;
  });

  const secSelect = document.getElementById("clSection");
  DATA.sections.forEach(s => {
    secSelect.innerHTML += `<option value="${s.id}">${s.id}. ${s.title}</option>`;
  });

  renderChecklist();
  renderRolesGrid();
  renderQuestions();
  renderSigns();
  renderAuditLog();
});
</script>
</body>
</html>
"""

# 替換模板變數
html = HTML_TEMPLATE
html = html.replace("__GAME_LOGO__", game_logo_b64)
html = html.replace("__HZ_LOGO__", hz_logo_b64)
html = html.replace("__WBS_TABLE_HTML__", wbs_table_html)
html = html.replace("__WBS_PERSONAL_HTML__", wbs_personal_html)
html = html.replace("__DATA_JSON__", json.dumps(DATA, ensure_ascii=False))
html = html.replace("__GANTT_TASKS_JSON__", json.dumps(gantt_tasks, ensure_ascii=False))

# 寫入 index.html
output_path = root / "index.html"
output_path.write_text(html, encoding="utf-8")
print(f"Successfully generated {output_path} (size: {len(html.encode('utf-8'))} bytes)")
