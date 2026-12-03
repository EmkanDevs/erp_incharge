app_name = "erp_incharge"
app_title = "Erp Incharge"
app_publisher = "Accurate Systems"
app_description = "ERP INCHARGE"
app_email = "info@accuratesystems.com.sa"
app_license = "mit"

required_apps = ["erpnext"]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "erp_incharge",
# 		"logo": "/assets/erp_incharge/logo.png",
# 		"title": "Erp Incharge",
# 		"route": "/erp_incharge",
# 		"has_permission": "erp_incharge.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/erp_incharge/css/erp_incharge.css"
# app_include_js = "/assets/erp_incharge/js/erp_incharge.js"

# include js, css files in header of web template
# web_include_css = "/assets/erp_incharge/css/erp_incharge.css"
# web_include_js = "/assets/erp_incharge/js/erp_incharge.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "erp_incharge/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "erp_incharge/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "erp_incharge.utils.jinja_methods",
# 	"filters": "erp_incharge.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "erp_incharge.install.before_install"
# after_install = "erp_incharge.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "erp_incharge.uninstall.before_uninstall"
# after_uninstall = "erp_incharge.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "erp_incharge.utils.before_app_install"
# after_app_install = "erp_incharge.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "erp_incharge.utils.before_app_uninstall"
# after_app_uninstall = "erp_incharge.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "erp_incharge.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

doc_events = {
	"Workflow": {
		"before_validate": "erp_incharge.erp_incharge.doc_events.workflow.before_validate",
	}
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"erp_incharge.tasks.all"
# 	],
# 	"daily": [
# 		"erp_incharge.tasks.daily"
# 	],
# 	"hourly": [
# 		"erp_incharge.tasks.hourly"
# 	],
# 	"weekly": [
# 		"erp_incharge.tasks.weekly"
# 	],
# 	"monthly": [
# 		"erp_incharge.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "erp_incharge.install.before_tests"

# Overriding Methods
# ------------------------------
#
override_whitelisted_methods = {
	"erpnext.selling.doctype.sales_order.sales_order.make_project": "erp_incharge.override_whitelisted.sales_order.make_project"
}
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "erp_incharge.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["erp_incharge.utils.before_request"]
# after_request = ["erp_incharge.utils.after_request"]

# Job Events
# ----------
# before_job = ["erp_incharge.utils.before_job"]
# after_job = ["erp_incharge.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"erp_incharge.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }


fixtures = [
	{"dt": "Custom Field", "filters": [["module", "in", "Erp Incharge"]]},
	{"doctype": "DocType", "filters": [["name", "in", ["Proforma Invoice"]]]},
]
