from copy import deepcopy

from django.shortcuts import render

STATUS_COLORS = [
    "bg-amber-700",
    "bg-blue-600",
    "bg-slate-500",
    "bg-emerald-600",
    "bg-zinc-500",
    "bg-rose-700",
    "bg-violet-600",
]

APPROVALS = [
    {
        "id": 1,
        "due_date": "IMMEDIATELY",
        "tag": "High",
        "company": "BECI",
        "group": "DEV Continuous Improvement",
        "description": "Google Cloud service payment request",
        "panel_title": "Google Cloud service payment request",
        "amount": "79,260.00",
        "local_amount": "$2,642.00",
        "statuses": ["OT", "RJ", "DW", "OM"],
        "overdue": False,
        "urgent": True,
        "details": [
            ("Due Date", "Immediately"),
            ("Posting Date", "19.11.2021"),
            ("FI No.", "33000001"),
            ("Purchasing Group", "DEV Continuous Improvement"),
            ("Company", "BECI"),
            ("PR No.", "1055098503"),
            ("PO No.", "8820211117"),
            ("PR Header Note", "Google Cloud production services for internal apps"),
            ("Vendor", "Google Cloud Korea LLC"),
            ("Tax Code", "D7"),
            ("Assignment", "CL611101"),
            ("Payment Term", "15 Days"),
            ("Document Date", "17.11.2021"),
            ("Reference", "GCP-NOV-2021"),
        ],
    },
    {
        "id": 2,
        "due_date": "20 Nov 2021",
        "tag": "Review",
        "company": "BKK",
        "group": "Accounting and Administration",
        "description": "Computer maintenance software payment request for the IT team",
        "panel_title": "Computer maintenance expense payment request for the IT team",
        "amount": "55,426.00",
        "local_amount": "",
        "statuses": ["NP", "DW", "KS", "PV", "SC"],
        "overdue": True,
        "urgent": True,
        "details": [
            ("Due Date", "20.11.2021"),
            ("Posting Date", "18.11.2021"),
            ("FI No.", "33000004"),
            ("Purchasing Group", "COAFR Accounting and Administration"),
            ("Company", "BKK"),
            ("PR No.", "1055098506"),
            ("PO No.", "8820211120"),
            ("PR Header Note", "Computer maintenance expense for the IT team"),
            ("Vendor", "Bangkok Digital Tech Co., Ltd."),
            ("Tax Code", "D7"),
            ("Assignment", "IV641101"),
            ("Payment Term", "30 Days"),
            ("Document Date", "05.11.2021"),
            ("Reference", "--"),
        ],
    },
    {
        "id": 3,
        "due_date": "01 Dec 2021",
        "tag": "Routine",
        "company": "BECW",
        "group": "IT ERP",
        "description": "Network system service payment request",
        "panel_title": "Network system service payment request",
        "amount": "6,510.00",
        "local_amount": "",
        "statuses": ["OT", "RJ", "DW", "OM"],
        "overdue": False,
        "urgent": False,
        "details": [
            ("Due Date", "01.12.2021"),
            ("Posting Date", "22.11.2021"),
            ("FI No.", "33000006"),
            ("Purchasing Group", "IT ERP"),
            ("Company", "BECW"),
            ("PR No.", "1055098511"),
            ("PO No.", "8820211128"),
            ("PR Header Note", "Network monitoring system service renewal"),
            ("Vendor", "Network Core Services Ltd."),
            ("Tax Code", "D7"),
            ("Assignment", "NT762115"),
            ("Payment Term", "30 Days"),
            ("Document Date", "15.11.2021"),
            ("Reference", "NET-2021-12"),
        ],
    },
    {
        "id": 4,
        "due_date": "05 Dec 2021",
        "tag": "Routine",
        "company": "BECW",
        "group": "TECH Support and Assets",
        "description": "Office utility service expense payment request",
        "panel_title": "Office utility service expense payment request",
        "amount": "16,530.00",
        "local_amount": "",
        "statuses": ["FB", "DW", "GR", "WY", "BA", "UI"],
        "overdue": False,
        "urgent": False,
        "details": [
            ("Due Date", "05.12.2021"),
            ("Posting Date", "25.11.2021"),
            ("FI No.", "33000009"),
            ("Purchasing Group", "TECH Support and Assets"),
            ("Company", "BECW"),
            ("PR No.", "1055098518"),
            ("PO No.", "8820211134"),
            ("PR Header Note", "Office utility service expense for branch support"),
            ("Vendor", "Metro Utility Services Co., Ltd."),
            ("Tax Code", "D7"),
            ("Assignment", "UT531201"),
            ("Payment Term", "45 Days"),
            ("Document Date", "21.11.2021"),
            ("Reference", "OFFICE-UTIL-44"),
        ],
    },
    {
        "id": 5,
        "due_date": "01 Dec 2021",
        "tag": "Routine",
        "company": "BECW",
        "group": "IT ERP",
        "description": "Software license expense payment request for annual staff use",
        "panel_title": "Software license expense payment request for annual staff use",
        "amount": "6,510.00",
        "local_amount": "",
        "statuses": ["OT", "RJ", "DW", "OM"],
        "overdue": False,
        "urgent": False,
        "details": [
            ("Due Date", "01.12.2021"),
            ("Posting Date", "23.11.2021"),
            ("FI No.", "33000011"),
            ("Purchasing Group", "IT ERP"),
            ("Company", "BECW"),
            ("PR No.", "1055098523"),
            ("PO No.", "8820211137"),
            ("PR Header Note", "Annual software license renewal for office staff"),
            ("Vendor", "Workspace Licensing Partners"),
            ("Tax Code", "D7"),
            ("Assignment", "LC441203"),
            ("Payment Term", "30 Days"),
            ("Document Date", "16.11.2021"),
            ("Reference", "LICENSE-2022"),
        ],
    },
]

DEFAULT_SELECTED_ID = 2


def build_ui(theme):
    dark = theme == "dark"
    return {
        "app": "bg-slate-950 text-slate-100" if dark else "bg-[#f5f6f8] text-slate-800",
        "sidebar": "border-slate-800 bg-slate-900" if dark else "border-slate-200 bg-white",
        "panel": "border-slate-800 bg-slate-900" if dark else "border-slate-200 bg-white",
        "header": "border-slate-800 bg-slate-900" if dark else "border-slate-200 bg-white",
        "title": "text-white" if dark else "text-slate-900",
        "muted": "text-slate-400" if dark else "text-slate-500",
        "secondary_text": "text-slate-300" if dark else "text-slate-700",
        "nav_idle": "text-slate-400 hover:text-slate-200" if dark else "text-slate-500 hover:text-slate-700",
        "top_button": "bg-slate-700 hover:bg-slate-600 text-white" if dark else "bg-slate-700 hover:bg-slate-800 text-white",
        "filter_wrap": "border-slate-800 bg-slate-900" if dark else "border-slate-200 bg-white",
        "input": (
            "border-slate-700 bg-slate-950 text-slate-100 placeholder:text-slate-500 focus:border-blue-500"
            if dark
            else "border-slate-200 bg-white text-slate-800 placeholder:text-slate-400 focus:border-blue-500"
        ),
        "table_wrap": "border-slate-800 bg-slate-900" if dark else "border-slate-200 bg-white",
        "thead": "bg-slate-900 text-slate-400" if dark else "bg-slate-50 text-slate-500",
        "row_even": "bg-slate-900" if dark else "bg-white",
        "row_odd": "bg-slate-900/70" if dark else "bg-slate-50/40",
        "row_active": "bg-blue-950/50" if dark else "bg-blue-50",
        "border": "border-slate-800" if dark else "border-slate-200",
        "footer_button": "border-slate-700 hover:bg-slate-800" if dark else "border-slate-200 hover:bg-slate-50",
        "close_button": "text-slate-500 hover:text-slate-300" if dark else "text-slate-400 hover:text-slate-600",
        "divider": "divide-slate-800" if dark else "divide-slate-100",
        "tab_idle": "text-slate-400 hover:text-slate-200" if dark else "text-slate-500 hover:text-slate-700",
        "info_value": "text-slate-200" if dark else "text-slate-800",
        "icon_text": "text-slate-500" if dark else "text-slate-400",
        "profile": "bg-slate-700 text-slate-100" if dark else "bg-slate-200 text-slate-700",
        "toggle_wrap": "bg-slate-950 border-slate-700" if dark else "bg-slate-100 border-slate-200",
        "toggle_active": "bg-slate-700 text-white shadow" if dark else "bg-white text-slate-900 shadow",
        "toggle_idle": "text-slate-400 hover:text-slate-200" if dark else "text-slate-500 hover:text-slate-700",
        "filter_chip": (
            "border-slate-700 bg-slate-950 text-slate-300 hover:bg-slate-800"
            if dark
            else "border-slate-200 bg-white text-slate-600 hover:bg-slate-50"
        ),
        "date_box": (
            "border-slate-700 bg-slate-950 text-slate-400 hover:bg-slate-800"
            if dark
            else "border-slate-200 bg-white text-slate-500 hover:bg-slate-50"
        ),
        "select_arrow": "text-slate-500" if dark else "text-slate-400",
    }


def get_theme(request):
    query_theme = request.GET.get("theme")
    if query_theme in {"light", "dark"}:
        return query_theme, True

    cookie_theme = request.COOKIES.get("dashboard_theme")
    if cookie_theme in {"light", "dark"}:
        return cookie_theme, False

    return "light", False


def get_selected_id(request):
    try:
        return int(request.GET.get("selected", DEFAULT_SELECTED_ID))
    except (TypeError, ValueError):
        return DEFAULT_SELECTED_ID


def decorate_approvals(theme):
    dark = theme == "dark"
    approvals = []

    for approval in APPROVALS:
        item = deepcopy(approval)
        item["status_items"] = [
            {"label": status, "color_class": STATUS_COLORS[index % len(STATUS_COLORS)]}
            for index, status in enumerate(item["statuses"])
        ]
        item["due_class"] = (
            "bg-blue-100 text-blue-700"
            if item["due_date"] == "IMMEDIATELY"
            else "bg-slate-800 text-slate-300"
            if dark
            else "bg-slate-100 text-slate-600"
        )
        item["badges"] = []
        if item["overdue"]:
            item["badges"].append({"label": "OVERDUE", "tone_class": "bg-violet-50 text-violet-700 border-violet-200"})
        if item["urgent"]:
            item["badges"].append({"label": "URGENT", "tone_class": "bg-orange-50 text-orange-700 border-orange-200"})
        approvals.append(item)

    return approvals


def approval_dashboard(request):
    theme, persist_theme = get_theme(request)
    approvals = decorate_approvals(theme)
    selected_id = get_selected_id(request)
    selected = next((item for item in approvals if item["id"] == selected_id), None) or next(
        item for item in approvals if item["id"] == DEFAULT_SELECTED_ID
    )

    response = render(
        request,
        "dashboard/index.html",
        {
            "approvals": approvals,
            "selected": selected,
            "theme": theme,
            "ui": build_ui(theme),
        },
    )
    if persist_theme:
        response.set_cookie("dashboard_theme", theme, max_age=60 * 60 * 24 * 30)
    return response
