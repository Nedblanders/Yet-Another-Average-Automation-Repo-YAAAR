# SNMP MIB module (CISCO-RTTMON-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RTTMON-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:01:08 2026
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

ciscoRttMonCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 62)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapability.setRevisions(
        ("2006-03-02 00:00",
         "2005-12-14 00:00",
         "2005-06-09 00:00",
         "2005-05-01 00:00",
         "2004-05-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapability.setLastUpdated("200603020000Z")
if mibBuilder.loadTexts:
    ciscoRttMonCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRttMonCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsla@cisco.com")
if mibBuilder.loadTexts:
    ciscoRttMonCapability.setDescription("Agent capabilities for CISCO-RTTMON-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRttMonCapabilityRev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 62, 1)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapabilityRev1.setProductRelease("Cisco IOS 12.3(6th)T")
if mibBuilder.loadTexts:
    ciscoRttMonCapabilityRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapabilityRev1.setDescription("Cisco RTTMON MIB capabilities")

ciscoRttMonCapV12R0402ndT = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 62, 2)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0402ndT.setProductRelease("Cisco IOS 12.4(2nd)T")
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0402ndT.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0402ndT.setDescription("Cisco RTTMON MIB capabilities")

ciscoRttMonCapV12R0206thSX = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 62, 3)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0206thSX.setProductRelease("Cisco IOS 12.2(6th)SX")
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0206thSX.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0206thSX.setDescription("Cisco RTTMON MIB capabilities")

ciscoRttMonCapV12R0403rdT = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 62, 4)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0403rdT.setProductRelease("Cisco IOS 12.4(3rd)T")
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0403rdT.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0403rdT.setDescription("Cisco RTTMON MIB capabilities")

ciscoRttMonCapCRS1V3R3 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 62, 5)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapCRS1V3R3.setProductRelease("Cisco IOS XR release 3.3 for CRS-1")
if mibBuilder.loadTexts:
    ciscoRttMonCapCRS1V3R3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapCRS1V3R3.setDescription("Cisco RTTMON MIB capabilities.")

ciscoRttMonCapV12R0201SRB = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 62, 6)
)
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0201SRB.setProductRelease("Cisco IOS 12.2(01)SRB")
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0201SRB.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRttMonCapV12R0201SRB.setDescription("Cisco RTTMON MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RTTMON-CAPABILITY",
    **{"ciscoRttMonCapability": ciscoRttMonCapability,
       "ciscoRttMonCapabilityRev1": ciscoRttMonCapabilityRev1,
       "ciscoRttMonCapV12R0402ndT": ciscoRttMonCapV12R0402ndT,
       "ciscoRttMonCapV12R0206thSX": ciscoRttMonCapV12R0206thSX,
       "ciscoRttMonCapV12R0403rdT": ciscoRttMonCapV12R0403rdT,
       "ciscoRttMonCapCRS1V3R3": ciscoRttMonCapCRS1V3R3,
       "ciscoRttMonCapV12R0201SRB": ciscoRttMonCapV12R0201SRB}
)
