import frappe 

def before_validate(self, method):
    client_script_name = f"{self.document_type}-Ask For Confirmation"
    
    # If both conditions are true, create or update the client script
    if self.is_active and self.custom_ask_for_confirmation:
        # Create and insert new client script
        client_script = frappe.new_doc("Client Script")
        client_script.dt = self.document_type
        client_script.script_type = "Client"
        client_script.enabled = 1
        client_script.name = client_script_name
        client_script.script = generate_client_script(self.document_type)
        client_script.insert()
        frappe.db.commit()
    # If either condition is false, delete the client script if it exists
    else:
        if frappe.db.exists("Client Script", client_script_name):
            frappe.delete_doc("Client Script", client_script_name)
            frappe.db.commit()

def generate_client_script(document_type):
    return f"frappe.ui.form.on('{document_type}', " +"""{
        // Handle workflow confirmation
    before_workflow_action: function(frm) {
        return new Promise((resolve) => {
            const confirmed = window.confirm('Are you sure you want to change the workflow state?');
            
            if (confirmed) {
                resolve();
            } else {
                cleanupUI();
                resolve(false);
            }
        }).then(result => {
            if (result === false) {
                throw new Error('Workflow action cancelled by user');
            }
            return result;
        });
    },
    
    // Add cleanup after workflow action
    after_workflow_action: function(frm) {
        cleanupUI();
    },
    
    // Handle duplication action
    setup: function(frm) {
        // Patch the original duplicate method
        if (frm.original_duplicate) return; // Avoid double patching
        
        frm.original_duplicate = frm.duplicate;
        
        frm.duplicate = function() {
            // Before duplication
            cleanupUI();
            
            // Call original method
            frm.original_duplicate.apply(frm, arguments);
            
            // After duplication
            setTimeout(cleanupUI, 500);
            setTimeout(cleanupUI, 1000);
            setTimeout(cleanupUI, 1500);
        };
    },
    
    // General refresh handler for safety
    refresh: function(frm) {
        cleanupUI();
    }
});

// Helper function to clean up UI issues
function cleanupUI() {
    $('.modal-backdrop').remove();
    $('body').removeClass('modal-open');
    $('body').css('overflow', '');
    $('body').css('padding-right', '');
    
    // Fix any frozen screens
    frappe.dom.unfreeze();
    
    // Ensure scrolling is enabled
    $('html, body').css({
        'overflow': '',
        'height': ''
    });
}
    """