# SNMP MIB module (CISCO-CATOS-ACL-QOS-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CATOS-ACL-QOS-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:55 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCatOSAclQosCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 325)
)
if mibBuilder.loadTexts:
    ciscoCatOSAclQosCapability.setRevisions(
        ("2008-03-17 00:00",
         "2006-06-29 00:00",
         "2005-09-06 00:00",
         "2004-06-24 00:00",
         "2004-01-27 00:00",
         "2003-12-19 00:00",
         "2003-08-25 10:00")
    )
if mibBuilder.loadTexts:
    ciscoCatOSAclQosCapability.setLastUpdated("200803170000Z")
if mibBuilder.loadTexts:
    ciscoCatOSAclQosCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCatOSAclQosCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCatOSAclQosCapability.setDescription("The agent capabilities description of CISCO-CATOS-ACL-QOS-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

caqCapabilityV08R0101Cat6KPfc = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 1)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0101Cat6KPfc2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 2)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc2.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC2
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc2.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0101Cat6KPfc3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 3)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc3.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat6KPfc3.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0101Cat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 4)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat4K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 4000 series
                         devices.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0101Cat4K.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0301Cat6KPfc = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 5)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0301Cat6KPfc2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 6)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc2.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC2
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc2.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0301Cat6KPfc3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 7)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc3.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0301Cat6KPfc3.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0401Cat6KPfc = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 8)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc.setProductRelease("""\
Cisco CatOS 8.4(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0401Cat6KPfc2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 9)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc2.setProductRelease("""\
Cisco CatOS 8.4(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC2
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc2.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0401Cat6KPfc3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 10)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc3.setProductRelease("""\
Cisco CatOS 8.4(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc3.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0401Cat6KPfc3b = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 11)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc3b.setProductRelease("""\
Cisco CatOS 8.4(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3B
                         or PFC3BXL card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc3b.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0401Cat6KPfc3b.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0501Cat6KPfc = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 12)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc.setProductRelease("""\
Cisco CatOS 8.5(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0501Cat6KPfc2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 13)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc2.setProductRelease("""\
Cisco CatOS 8.5(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC2
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc2.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0501Cat6KPfc3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 14)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc3.setProductRelease("""\
Cisco CatOS 8.5(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc3.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0501Cat6KPfc3b = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 15)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc3b.setProductRelease("""\
Cisco CatOS 8.5(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3B
                         or PFC3BXL card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc3b.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0501Cat6KPfc3b.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0601Cat6KPfc = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 16)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc.setProductRelease("""\
Cisco CatOS 8.6(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0601Cat6KPfc2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 17)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc2.setProductRelease("""\
Cisco CatOS 8.6(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC2
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc2.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0601Cat6KPfc3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 18)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc3.setProductRelease("""\
Cisco CatOS 8.6(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc3.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0601Cat6KPfc3b = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 19)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc3b.setProductRelease("""\
Cisco CatOS 8.6(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3B
                         or PFC3BXL card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc3b.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0601Cat6KPfc3b.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0701Cat6KPfc = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 20)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc.setProductRelease("""\
Cisco CatOS 8.7(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0701Cat6KPfc2 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 21)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc2.setProductRelease("""\
Cisco CatOS 8.7(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC2
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc2.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0701Cat6KPfc3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 22)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc3.setProductRelease("""\
Cisco CatOS 8.7(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3
                         card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc3.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")

caqCapabilityV08R0701Cat6KPfc3b = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 325, 23)
)
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc3b.setProductRelease("""\
Cisco CatOS 8.7(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices with PFC3B
                         or PFC3BXL card.""")
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc3b.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caqCapabilityV08R0701Cat6KPfc3b.setDescription("CISCO-CATOS-ACL-QOS-MIB agent capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CATOS-ACL-QOS-CAPABILITY",
    **{"ciscoCatOSAclQosCapability": ciscoCatOSAclQosCapability,
       "caqCapabilityV08R0101Cat6KPfc": caqCapabilityV08R0101Cat6KPfc,
       "caqCapabilityV08R0101Cat6KPfc2": caqCapabilityV08R0101Cat6KPfc2,
       "caqCapabilityV08R0101Cat6KPfc3": caqCapabilityV08R0101Cat6KPfc3,
       "caqCapabilityV08R0101Cat4K": caqCapabilityV08R0101Cat4K,
       "caqCapabilityV08R0301Cat6KPfc": caqCapabilityV08R0301Cat6KPfc,
       "caqCapabilityV08R0301Cat6KPfc2": caqCapabilityV08R0301Cat6KPfc2,
       "caqCapabilityV08R0301Cat6KPfc3": caqCapabilityV08R0301Cat6KPfc3,
       "caqCapabilityV08R0401Cat6KPfc": caqCapabilityV08R0401Cat6KPfc,
       "caqCapabilityV08R0401Cat6KPfc2": caqCapabilityV08R0401Cat6KPfc2,
       "caqCapabilityV08R0401Cat6KPfc3": caqCapabilityV08R0401Cat6KPfc3,
       "caqCapabilityV08R0401Cat6KPfc3b": caqCapabilityV08R0401Cat6KPfc3b,
       "caqCapabilityV08R0501Cat6KPfc": caqCapabilityV08R0501Cat6KPfc,
       "caqCapabilityV08R0501Cat6KPfc2": caqCapabilityV08R0501Cat6KPfc2,
       "caqCapabilityV08R0501Cat6KPfc3": caqCapabilityV08R0501Cat6KPfc3,
       "caqCapabilityV08R0501Cat6KPfc3b": caqCapabilityV08R0501Cat6KPfc3b,
       "caqCapabilityV08R0601Cat6KPfc": caqCapabilityV08R0601Cat6KPfc,
       "caqCapabilityV08R0601Cat6KPfc2": caqCapabilityV08R0601Cat6KPfc2,
       "caqCapabilityV08R0601Cat6KPfc3": caqCapabilityV08R0601Cat6KPfc3,
       "caqCapabilityV08R0601Cat6KPfc3b": caqCapabilityV08R0601Cat6KPfc3b,
       "caqCapabilityV08R0701Cat6KPfc": caqCapabilityV08R0701Cat6KPfc,
       "caqCapabilityV08R0701Cat6KPfc2": caqCapabilityV08R0701Cat6KPfc2,
       "caqCapabilityV08R0701Cat6KPfc3": caqCapabilityV08R0701Cat6KPfc3,
       "caqCapabilityV08R0701Cat6KPfc3b": caqCapabilityV08R0701Cat6KPfc3b}
)
