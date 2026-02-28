# SNMP MIB module (CISCO-ENHANCED-SLB-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENHANCED-SLB-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:46 2026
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

ciscoEnhancedSlbCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 507)
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapability.setRevisions(
        ("2008-07-07 00:00",
         "2008-02-08 00:00",
         "2006-05-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapability.setLastUpdated("200807070000Z")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapability.setDescription("The capabilities description of CISCO-ENHANCED-SLB-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoEnhancedSlbCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 507, 1)
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapACSWV03R000.setDescription("ACSW (Application Control Software) 3.0 CISCO ENHANCED SLB MIB capabilities")

ciscoEnhancedSlbCapc4710aceVA1R70 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 507, 2)
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapc4710aceVA1R70.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine 
                    Appliance""")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapc4710aceVA1R70.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapc4710aceVA1R70.setDescription("ACSW (Application Control Software) A1(7) CISCO ENHANCED SLB MIB capabilities")

ciscoEnhancedSlbCapc4710aceVA3R10 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 507, 3)
)
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapc4710aceVA3R10.setProductRelease("""\
ACSW (Application Control Software) A3(1.0)
                    for ACE 4710 Application Control Engine 
                    Appliance""")
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapc4710aceVA3R10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnhancedSlbCapc4710aceVA3R10.setDescription("ACSW (Application Control Software) A3(1.0) CISCO ENHANCED SLB MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENHANCED-SLB-CAPABILITY",
    **{"ciscoEnhancedSlbCapability": ciscoEnhancedSlbCapability,
       "ciscoEnhancedSlbCapACSWV03R000": ciscoEnhancedSlbCapACSWV03R000,
       "ciscoEnhancedSlbCapc4710aceVA1R70": ciscoEnhancedSlbCapc4710aceVA1R70,
       "ciscoEnhancedSlbCapc4710aceVA3R10": ciscoEnhancedSlbCapc4710aceVA3R10}
)
