# SNMP MIB module (CISCO-WAN-OPTIMIZATION-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-OPTIMIZATION-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:20:03 2026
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

ciscoWanOptimizationCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 611)
)
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapability.setRevisions(
        ("2015-11-09 00:00",
         "2015-10-05 00:00",
         "2012-06-23 00:00",
         "2012-06-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapability.setLastUpdated("201511090000Z")
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-waas@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapability.setDescription("Agent capabilities for CISCO-WAN-OPTIMIZATION MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoWanOptimizationCapabilityWAASV4R4 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 611, 1)
)
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV4R4.setProductRelease("""\
OS=WAAS
                     OSVERSION=V4R4""")
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV4R4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV4R4.setDescription("Agent capabilities for CISCO-WAN-OPTIMIZATION-MIB of WAAS V4R4")

ciscoWanOptimizationCapabilityWAASV5R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 611, 2)
)
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV5R0.setProductRelease("""\
OS=WAAS
                     OSVERSION=V5R0""")
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV5R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV5R0.setDescription("Agent capability for CISCO-WAN-OPTIMIZATION-MIB of WAAS V5R0")

ciscoWanOptimizationCapabilityWAASV6R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 611, 3)
)
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV6R0.setProductRelease("""\
OS=WAAS
                     OSVERSION=V6R0""")
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV6R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanOptimizationCapabilityWAASV6R0.setDescription("Agent capability for CISCO-WAN-OPTIMIZATION-MIB of WAAS V6R0")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-OPTIMIZATION-CAPABILITY",
    **{"ciscoWanOptimizationCapability": ciscoWanOptimizationCapability,
       "ciscoWanOptimizationCapabilityWAASV4R4": ciscoWanOptimizationCapabilityWAASV4R4,
       "ciscoWanOptimizationCapabilityWAASV5R0": ciscoWanOptimizationCapabilityWAASV5R0,
       "ciscoWanOptimizationCapabilityWAASV6R0": ciscoWanOptimizationCapabilityWAASV6R0}
)
