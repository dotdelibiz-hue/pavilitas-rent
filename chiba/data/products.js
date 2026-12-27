/* 商品データ（仮）
 * price: 基本料金（税別・3日間まで同額） / extra: 4日目以降の延長1日あたり（税別）
 * stock: 自社在庫数（仮） / icon: assets/js/icons.js のキー
 * 在庫表（自社備品在庫表）の確定後に差し替える想定。
 */
window.CATEGORIES = [
  { id: "tent",    name: "テント・タープ",       en: "TENT",      icon: "tent",      desc: "ゴリラワンタッチテントから大型集会テントまで" },
  { id: "hutte",   name: "ヒュッテ（木の小屋）", en: "HÜTTE",     icon: "hutte",     desc: "手動で立ち上げるスマート、丈夫で広いロイヤル" },
  { id: "table",   name: "テーブル・チェア",     en: "FURNITURE", icon: "chair",     desc: "ビアテーブル・丸椅子・長椅子・クロス" },
  { id: "power",   name: "発電機・電源・照明",   en: "POWER",     icon: "power",     desc: "インバーター発電機・コードリール・投光器" },
  { id: "season",  name: "冷暖房・季節用品",     en: "SEASONAL",  icon: "season",    desc: "こたつ・ヒーター・ミストファン" },
  { id: "venue",   name: "会場設営・サイン",     en: "VENUE",     icon: "venue",     desc: "トラスゲート・看板・のぼり・バリケード" },
  { id: "av",      name: "音響・映像",           en: "AUDIO/VISUAL", icon: "av",     desc: "PA・マイク・プロジェクター・モニター" },
  { id: "festival",name: "縁日・模擬店",         en: "FESTIVAL",  icon: "festival",  desc: "射的・輪投げ・綿菓子機・かき氷機" },
  { id: "kitchen", name: "厨房・調理機器",       en: "KITCHEN",   icon: "kitchen",   desc: "作業台・鉄板焼台・ガスコンロ・シンク" },
  { id: "logistics", name: "運搬・その他",      en: "LOGISTICS", icon: "cart",      desc: "台車・かご車・コンテナ" }
];

window.PRODUCTS = [
  // テント
  { id: "T-001", imgNote: "イメージ（当社の青白テントをもとにAIで作成）", cat: "tent", img: "assets/img/products/gorilla-tent.jpg?v=3", name: "ゴリラワンタッチテント 3.0m×6.0m", price: 16500, extra: 3300, stock: 8, icon: "tent", popular: true, setup: true,
    spec: { "サイズ": "W6.0×D3.0×H2.6m", "重量": "約45kg", "材質": "スチールフレーム／ターポリン天幕" },
    desc: "物販ブースや受付、休憩所に。大人2名で約10分で設営できます。横幕・ウエイトは別途。" },
  { id: "T-002", cat: "tent", name: "ワンタッチテント 2.0m×2.0m", price: 6600, extra: 1320, stock: 24, icon: "tent", setup: false,
    spec: { "サイズ": "W2.0×D2.0×H2.5m", "重量": "約18kg" }, desc: "マルシェ・フリマの1区画にちょうど良いサイズ。" },
  { id: "T-003", imgNote: "イメージ（当社の青白テントをもとにAIで作成）", cat: "tent", img: "assets/img/products/gorilla-tent.jpg?v=3", name: "ゴリラワンタッチテント 3.0m×3.0m", price: 9900, extra: 1980, stock: 6, icon: "tent", popular: true, setup: false,
    spec: { "サイズ": "W3.0×D3.0×H2.6m", "重量": "約28kg" }, desc: "キッチンカー横の客席や救護所など汎用性の高い定番サイズ。" },
  { id: "T-004", cat: "tent", name: "テント用 横幕（3m用）", price: 1650, extra: 330, stock: 20, icon: "tent", setup: false,
    spec: { "サイズ": "3.0m幅", "色": "白" }, desc: "風よけ・目隠しに。マジックテープで取り付け。" },
  { id: "T-005", cat: "tent", name: "テント用 ウエイト 20kg", price: 880, extra: 176, stock: 120, icon: "weight", setup: false,
    spec: { "重量": "20kg", "形状": "脚かぶせ型" }, desc: "屋外ではテント1張につき4個以上を推奨します。" },
  { id: "T-006", cat: "tent", name: "楽屋テント 2.0m×2.0m（四方幕付）", price: 8000, extra: 1600, stock: 5, icon: "tent", setup: false, isNew: true,
    spec: { "サイズ": "W2.0×D2.0×H2.5m", "付属": "四方幕" }, desc: "出演者の着替え・控室や、救護・授乳スペースに。" },
  { id: "T-007", cat: "tent", name: "紅白幕（3m×6mテント用）", price: 1300, extra: 260, stock: 3, icon: "flag", setup: false, isNew: true,
    spec: { "対応": "3.0m×6.0mテント" }, desc: "お祭り・式典の受付や本部テントを華やかに。" },
  { id: "T-008", cat: "tent", name: "白横幕（3m×6mテント用）", price: 1300, extra: 260, stock: 8, icon: "flag", setup: false, isNew: true,
    spec: { "対応": "3.0m×6.0mテント" }, desc: "3m×6mテントの側面に付ける風よけ・目隠し用。" },

  // ヒュッテ（quote: true ＝「〜から」の料金。期間・運搬は個別見積、在庫表示とカード決済なし）
  // 寸法の出典：出店者向け提出書類のブースレイアウト図（スマート／ロイヤル）
  { id: "H-001", cat: "hutte", quote: true, name: "スマートヒュッテ（小型）", price: 250000, extra: 0, icon: "hutteS", setup: false, isNew: true,
    priceNote: "ご利用前の研修（レクチャー）が必要です。",
    spec: { "サイズ": "間口2.9×奥行2.0m", "販売窓": "幅2.2×高さ1.1m", "移動": "車輪付き", "立ち上げ": "手動（事前の研修が必要）" },
    desc: "車輪で動かせる小さめのヒュッテ。ご利用前に研修日を設けます。レクチャーを受けていただければ、職人を呼ばずに手動で立ち上げられます。" },
  { id: "H-002", cat: "hutte", quote: true, img: "assets/img/products/royal-hutte.jpg", imgNote: "当社の使用風景より（看板・装飾は含みません）", name: "ロイヤルヒュッテ（大型）", price: 300000, extra: 0, icon: "hutte", setup: true, isNew: true,
    priceNote: "職人による施工費が別途かかります。",
    spec: { "サイズ": "間口3.73×奥行2.82m（外寸）", "カウンター開口": "幅2.64m・折れ戸", "施工": "職人による組み立て（施工費別途）" },
    desc: "丈夫で広めの木製ヒュッテ。調理機器を置く飲食店や、会場の顔になる売り場に。組み立ては職人が行うため、施工費が別途必要です。" },

  // テーブル・チェア
  { id: "F-001", imgNote: "当社の使用風景より（背景を一部整えています）", cat: "table", img: "assets/img/products/beer-table.jpg", name: "ビアテーブルセット（テーブル1台＋ベンチ2脚）", price: 3500, extra: 350, stock: 40, icon: "table", popular: true, setup: false,
    spec: { "サイズ": "W1800mm（目安）", "仕様": "折りたたみ式" }, desc: "フェスの客席・受付・物販に使える定番の折りたたみテーブル。" },
  { id: "F-002", cat: "table", name: "高強度テーブル 1800×600", price: 1650, extra: 330, stock: 20, icon: "table", setup: false,
    spec: { "サイズ": "W1800×D600×H700mm", "耐荷重": "約100kg" }, desc: "調理機器や重い商材を載せる用途に。" },
  { id: "F-003", img: "assets/img/products/round-stool.jpg", imgNote: "イメージ（AIで作成）", cat: "table", name: "丸椅子（スタッキング）", price: 220, extra: 44, stock: 300, icon: "stool", popular: true, setup: false,
    spec: { "座面高": "約450mm", "重量": "約1.5kg" }, desc: "10脚単位でのご注文がおすすめ。屋外の客席に。" },
  { id: "F-004", cat: "table", name: "パイプ椅子", price: 330, extra: 66, stock: 120, icon: "chair", setup: false,
    spec: { "座面高": "約430mm" }, desc: "式典・説明会・セミナーに。" },
  { id: "F-005", cat: "table", name: "長椅子（ベンチ）", price: 1320, extra: 264, stock: 8, icon: "bench", setup: false,
    spec: { "サイズ": "W1800×D300×H420mm" }, desc: "3人掛けの屋外用ベンチ。" },
  { id: "F-006", cat: "table", name: "テーブルクロス（白・1800用）", price: 550, extra: 110, stock: 40, icon: "cloth", setup: false,
    spec: { "サイズ": "1800×1200mm", "素材": "ポリエステル" }, desc: "受付・式典用。クリーニング済みでお届け。" },
  { id: "F-007", cat: "table", name: "カフェテーブル（MDF天板）", price: 1800, extra: 360, stock: 9, icon: "table", setup: false, isNew: true,
    spec: { "天板": "MDF" }, desc: "飲食エリアの立ち寄り席やワークショップに。" },
  { id: "F-008", cat: "table", name: "キャンプチェア（2脚セット）", price: 900, extra: 180, stock: 3, icon: "chair", setup: false, isNew: true,
    spec: { "内容": "折りたたみ椅子2脚" }, desc: "休憩所・出演者控室のくつろぎ席に。" },
  { id: "F-009", cat: "table", img: "assets/img/products/beer-table.jpg", imgNote: "当社の使用風景より（写真はセットです）", name: "ビアテーブル（テーブル単品）", price: 1800, extra: 180, stock: 40, icon: "table", setup: false, isNew: true,
    spec: { "サイズ": "W1800mm（目安）", "仕様": "折りたたみ式" }, desc: "ビアテーブルセットのテーブルのみ。ベンチを使わない立ち飲み席や受付台に。" },
  { id: "F-010", cat: "table", img: "assets/img/products/beer-table.jpg", imgNote: "当社の使用風景より（写真はセットです）", name: "ビアベンチ（ベンチ単品）", price: 1000, extra: 100, stock: 80, icon: "bench", setup: false, isNew: true,
    spec: { "サイズ": "W1800mm（目安）", "仕様": "折りたたみ式" }, desc: "ビアテーブルセットのベンチのみ。席を増やしたいときや休憩所に。" },

  // 発電機・電源・照明
  { id: "P-001", img: "assets/img/products/generator.jpg", imgNote: "イメージ（AIで作成）", cat: "power", name: "インバーター発電機 2000W", price: 13200, extra: 2640, stock: 14, icon: "power", popular: true, setup: false,
    spec: { "定格出力": "1.6kVA", "燃料": "ガソリン（満タン返却）", "連続運転": "約4時間", "騒音": "約53dB" },
    desc: "キッチンカー・屋台・照明用の定番機。精密機器にも使える正弦波出力。" },
  { id: "P-002", img: "assets/img/products/generator.jpg", imgNote: "イメージ（AIで作成）", cat: "power", name: "インバーター発電機 2500W", price: 16500, extra: 3300, stock: 1, icon: "power", setup: false,
    spec: { "定格出力": "2.5kVA", "燃料": "ガソリン" }, desc: "電気ケトル・ホットプレートなど消費電力の大きい機器向け。" },
  { id: "P-003", img: "assets/img/products/generator.jpg", imgNote: "イメージ（AIで作成）", cat: "power", name: "インバーター発電機 1600W", price: 11000, extra: 2200, stock: 1, icon: "power", setup: false,
    spec: { "定格出力": "1.6kVA", "重量": "約20kg" }, desc: "照明やレジなど小電力用途に。軽量で持ち運びやすいモデル。" },
  { id: "P-004", img: "assets/img/products/cord-reel.jpg", imgNote: "イメージ（当社の使用風景をもとにAIで作成）", cat: "power", name: "コードリール 30m", price: 1100, extra: 220, stock: 10, icon: "reel", setup: false,
    spec: { "長さ": "30m", "容量": "15A（巻いたまま7A）", "口数": "4口" }, desc: "屋外対応の防雨型。" },
  { id: "P-005", cat: "power", name: "延長コード 10m", price: 440, extra: 88, stock: 20, icon: "plug", setup: false,
    spec: { "長さ": "10m", "口数": "3口" }, desc: "ブース内の配線に。" },
  { id: "P-006", cat: "power", name: "LED投光器 50W（三脚付）", price: 2200, extra: 440, stock: 8, icon: "light", setup: false,
    spec: { "明るさ": "約5,000lm", "電源": "AC100V" }, desc: "夜間の会場照明・搬入口照明に。" },
  { id: "P-007", cat: "power", name: "電球ソケットコード（10灯）", price: 1650, extra: 330, stock: 35, icon: "light", setup: false,
    spec: { "長さ": "10m", "灯数": "10灯（LED電球付）" }, desc: "屋台の雰囲気づくりに。" },
  { id: "P-008", cat: "power", name: "LED投光器 80W（RGB・色変更）", price: 1800, extra: 360, stock: 8, icon: "light", setup: false, isNew: true,
    spec: { "消費電力": "80W", "機能": "リモコンで色変更" }, desc: "ステージやトラスゲート、樹木のライトアップに。" },
  { id: "P-009", cat: "power", name: "ストリングライト（屋外用）", price: 1800, extra: 360, stock: 36, icon: "light", setup: false, isNew: true,
    spec: { "用途": "会場装飾" }, desc: "飲食エリアの頭上に張ると夜の雰囲気が一気に出ます。" },
  { id: "P-010", cat: "power", name: "ミラーボールライト", price: 2500, extra: 500, stock: 4, icon: "light", setup: false, isNew: true,
    spec: { "電源": "100V" }, desc: "ナイトマーケットやダンスステージの演出に。" },

  // 季節
  { id: "S-001", img: "assets/img/products/kotatsu.jpg", imgNote: "イメージ（当社の使用風景をもとにAIで作成）", cat: "season", name: "こたつセット（こたつ・布団・畳シート）", price: 5500, extra: 1100, stock: 40, icon: "kotatsu", popular: true, setup: true,
    spec: { "サイズ": "天板 750×750mm", "セット内容": "こたつ本体・掛け布団・たたみシート" },
    desc: "冬の屋外イベントで大人気の「こたつ席」。電源（発電機または商用電源）が必要です。" },
  { id: "S-002", cat: "season", name: "置き畳（1枚）", price: 770, extra: 154, stock: 12, icon: "tatami", setup: false,
    spec: { "サイズ": "820×820mm" }, desc: "こたつ席や和の休憩スペースに。" },
  { id: "S-003", cat: "season", name: "ジェットヒーター", price: 8800, extra: 1760, stock: 4, icon: "heater", setup: false,
    spec: { "燃料": "灯油", "暖房目安": "テント2〜3張" }, desc: "冬季の大型テント内の暖房に。" },
  { id: "S-004", cat: "season", name: "ミストファン", price: 6600, extra: 1320, stock: 4, icon: "fan", setup: false,
    spec: { "給水": "タンク式／水道直結", "電源": "AC100V" }, desc: "夏祭り・スポーツ大会の熱中症対策に。" },

  // 会場設営
  { id: "V-001", img: "assets/img/products/truss-gate.jpg", imgNote: "イメージ（当社の使用風景をもとにAIで作成）", cat: "venue", name: "トラスゲート W5m×H3.5m", price: 33000, extra: 6600, stock: 2, icon: "gate", popular: true, setup: true,
    spec: { "サイズ": "W5.0×H3.5m（目安）", "材質": "アルミトラス" }, desc: "入場ゲート・フォトスポットに。バナー取り付け可。設営スタッフ付きプランあり。" },
  { id: "V-002", cat: "venue", name: "A型看板（A1サイズ）", price: 1650, extra: 330, stock: 10, icon: "sign", setup: false,
    spec: { "掲示面": "A1両面" }, desc: "案内・メニュー掲示に。" },
  { id: "V-003", cat: "venue", name: "のぼり旗ポール＋注水台", price: 770, extra: 154, stock: 30, icon: "flag", setup: false,
    spec: { "高さ": "約3m", "注水台": "約12kg（注水時）" }, desc: "のぼりは持ち込み、またはオリジナル制作も承ります。" },
  { id: "V-004", cat: "venue", name: "提灯（LED・吊り下げ）", price: 550, extra: 110, stock: 40, icon: "lantern", setup: false,
    spec: { "サイズ": "直径約24cm" }, desc: "お祭り・夜市の装飾に。" },
  { id: "V-005", cat: "venue", name: "バリケード（A型・折りたたみ）", price: 990, extra: 198, stock: 20, icon: "barricade", setup: false,
    spec: { "サイズ": "W1200×H800mm" }, desc: "動線誘導・立入禁止区域に。" },
  { id: "V-006", cat: "venue", name: "カラーコーン＋コーンバー（5セット）", price: 1650, extra: 330, stock: 10, icon: "cone", setup: false,
    spec: { "内容": "コーン5本・バー4本" }, desc: "駐車場・搬入路の区分けに。" },
  { id: "V-007", cat: "venue", name: "レッドカーペット", price: 4400, extra: 880, stock: 1, icon: "venue", setup: false, isNew: true,
    spec: { "用途": "入場・表彰" }, desc: "式典の入場や表彰式、フォトスポットに。" },
  { id: "V-008", cat: "venue", name: "チェーンポール（セット）", price: 900, extra: 180, stock: 1, icon: "barricade", setup: false, isNew: true,
    spec: { "用途": "整列・区画" }, desc: "受付の行列整理や立入禁止エリアの区切りに。" },

  // 音響・映像
  { id: "A-001", img: "assets/img/products/pa-set.jpg", imgNote: "イメージ（当社の使用風景をもとにAIで作成）", cat: "av", name: "ポータブルPAセット（マイク2本）", price: 22000, extra: 4400, stock: 1, icon: "speaker", popular: true, setup: true,
    spec: { "出力": "約150W", "内容": "スピーカー・ミキサー・ワイヤレスマイク2本・スタンド" }, desc: "開会式・ステージMC・ビンゴ大会に。オペレーター派遣も可能です。" },
  { id: "A-002", cat: "av", name: "ワイヤレスマイク（追加1本）", price: 3300, extra: 660, stock: 4, icon: "mic", setup: false,
    spec: { "方式": "B帯" }, desc: "PAセットへの追加用。" },
  { id: "A-003", cat: "av", name: "プロジェクター＋100インチスクリーン", price: 13200, extra: 2640, stock: 2, icon: "projector", setup: true,
    spec: { "明るさ": "5,000lm", "スクリーン": "100インチ自立式" }, desc: "説明会・上映会・屋内イベントに。" },
  { id: "A-004", cat: "av", name: "55型モニター（スタンド付）", price: 11000, extra: 2200, stock: 2, icon: "monitor", setup: false,
    spec: { "入力": "HDMI×2" }, desc: "受付案内・サイネージに。" },

  // 縁日
  { id: "E-001", img: "assets/img/products/shateki.jpg", imgNote: "当社の使用風景より", cat: "festival", name: "射的セット", price: 16500, extra: 3300, stock: 1, icon: "target", popular: true, setup: true,
    spec: { "内容": "コルク銃3丁・景品台・的" }, desc: "お祭り・子ども会の人気No.1。景品の手配もご相談ください。" },
  { id: "E-002", cat: "festival", name: "輪投げセット", price: 6600, extra: 1320, stock: 1, icon: "ring", setup: false,
    spec: { "内容": "輪10本・的台" }, desc: "小さなお子さまでも遊べる定番ゲーム。" },
  { id: "E-003", cat: "festival", name: "スーパーボールすくいセット", price: 8800, extra: 1760, stock: 1, icon: "ball", setup: false,
    spec: { "内容": "水槽・ポイ・ボール（消耗品別）" }, desc: "水を使わない屋内イベントでもOKなプール型。" },
  { id: "E-004", cat: "festival", name: "綿菓子機", price: 8800, extra: 1760, stock: 2, icon: "cotton", setup: false,
    spec: { "電源": "AC100V 1,000W" }, desc: "ザラメ・割り箸付きセットもご用意しています。" },
  { id: "E-005", cat: "festival", name: "かき氷機（電動）", price: 7700, extra: 1540, stock: 2, icon: "ice", setup: false,
    spec: { "電源": "AC100V" }, desc: "ブロック氷・バラ氷対応。シロップ別売。" },
  { id: "E-006", cat: "festival", name: "抽選ガラポン", price: 2500, extra: 500, stock: 1, icon: "festival", setup: false, isNew: true,
    spec: { "内容": "抽選器本体" }, desc: "スタンプラリーや来場者抽選会に。" },
  { id: "E-007", cat: "festival", name: "どぶ漬け水槽（85cm）", price: 4400, extra: 880, stock: 2, icon: "box", setup: false, isNew: true,
    spec: { "サイズ": "幅85cm" }, desc: "ラムネや缶ジュースを氷水で冷やして売る屋台に。" },

  // 厨房
  { id: "K-001", cat: "kitchen", name: "ステンレス作業台 1800", price: 4400, extra: 880, stock: 4, icon: "kitchen", setup: false,
    spec: { "サイズ": "W1800×D600×H800mm" }, desc: "模擬店の仕込み・盛り付けに。" },
  { id: "K-002", cat: "kitchen", name: "鉄板焼台（LPガス）", price: 11000, extra: 2200, stock: 2, icon: "grill", popular: true, setup: false,
    spec: { "鉄板": "900×450mm", "燃料": "LPガス（ボンベ別途）" }, desc: "焼きそば・お好み焼きに。保健所申請の書類サポートもご相談ください。" },
  { id: "K-003", cat: "kitchen", name: "2口ガスコンロ（LPガス）", price: 3300, extra: 660, stock: 4, icon: "stove", setup: false,
    spec: { "燃料": "LPガス" }, desc: "寸胴・鍋物に。" },
  { id: "K-004", cat: "kitchen", name: "簡易手洗いシンク（給排水タンク付）", price: 5500, extra: 1100, stock: 3, icon: "sink", setup: false,
    spec: { "タンク": "給水20L／排水20L" }, desc: "飲食出店時の手洗い設備に。" },

  // 運搬
  { id: "L-001", cat: "logistics", name: "平台車", price: 1100, extra: 220, stock: 1, icon: "cart", setup: false,
    spec: { "耐荷重": "約150kg" }, desc: "搬入出に。" },
  { id: "L-002", cat: "logistics", name: "かご台車（ロールボックス）", price: 1650, extra: 330, stock: 3, icon: "cart", setup: false,
    spec: { "サイズ": "W800×D600×H1700mm" }, desc: "大量の備品をまとめて運搬。" },
  { id: "L-003", cat: "logistics", name: "水中ポンプ 900W", price: 2500, extra: 500, stock: 2, icon: "sink", setup: false, isNew: true,
    spec: { "消費電力": "900W" }, desc: "雨天時のテント周りや水槽の排水に。" }
];

/* 主催者向けパック（規模の目安つき） */
window.PACKS = [
  { id: "pack-matsuri", name: "夏祭り主催パック（来場2,000〜3,000人）",
    items: [["T-001",6],["T-003",6],["T-004",12],["T-005",48],["F-001",40],["F-003",200],["F-005",8],["P-001",6],["P-004",8],["P-007",20],["P-006",6],["V-004",40],["V-001",1],["V-005",10],["V-006",4],["A-001",1],["A-002",2],["S-004",4],["E-001",1],["E-002",1],["E-003",1],["E-004",2],["E-005",2],["K-004",3]],
    note: "本部・救護・休憩・物販テント12張、客席200席、入場ゲート、ステージ音響、縁日5種、提灯40灯、熱中症対策まで" },
  { id: "pack-marche", name: "マルシェ主催パック（出店20ブース）",
    items: [["T-001",1],["T-002",20],["T-005",84],["F-001",42],["F-003",60],["V-003",10],["V-002",4],["P-001",2],["P-004",4]],
    note: "出店者20ブース分（2m×2mテント・ビアテーブル2台・椅子3脚）を主催者がまとめて手配。本部テント・案内看板・のぼり付き" },
  { id: "pack-winter", name: "こたつフェス主催パック（こたつ40卓）",
    items: [["S-001",40],["T-001",6],["T-004",12],["T-005",24],["S-003",2],["P-001",6],["P-004",8],["V-004",30],["F-001",6]],
    note: "こたつ40卓（160席）＋囲いテント6張＋ジェットヒーター・発電機・提灯" }
];
