package access

import data.access.financial

default allow = false  # Start with default deny

allow if {
    financial.allow == true  # Explicit check
}