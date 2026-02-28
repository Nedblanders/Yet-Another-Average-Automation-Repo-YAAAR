# SNMP MIB module (CISCO-WAN-TOPOLOGY-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-TOPOLOGY-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:21:02 2026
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

ciscoWanTopologyCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 254)
)
if mibBuilder.loadTexts:
    ciscoWanTopologyCapability.setRevisions(
        ("2003-01-15 00:00",
         "2002-10-31 00:00",
         "2001-10-10 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanTopologyCapability.setLastUpdated("200301150000Z")
if mibBuilder.loadTexts:
    ciscoWanTopologyCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanTopologyCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanTopologyCapability.setDescription("The Agent Capabilities for CISCO-WAN-TOPOLOGY-MIB. This MIB is used in the MGX8850 product family, which contains the MGX8850 and MGX8950 switches.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoWanTopologyCapabilityV3R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 254, 1)
)
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV3R00.setProductRelease("MGX8850 and BPX-SES Release 3.00")
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV3R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV3R00.setDescription("Persistent Topology MIB Capabilities.")

ciscoWanTopologyCapabilityV3R0020 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 254, 2)
)
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV3R0020.setProductRelease("MGX8850 and BPX-SES Release 3.0.20")
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV3R0020.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV3R0020.setDescription("Persistent Topology MIB Capabilities.")

ciscoWanTopologyCapabilityV4R0000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 254, 3)
)
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV4R0000.setProductRelease("MGX8850 and BPX-SES Release 4.0.00")
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV4R0000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanTopologyCapabilityV4R0000.setDescription("Persistent Topology MIB Capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-TOPOLOGY-CAPABILITY",
    **{"ciscoWanTopologyCapability": ciscoWanTopologyCapability,
       "ciscoWanTopologyCapabilityV3R00": ciscoWanTopologyCapabilityV3R00,
       "ciscoWanTopologyCapabilityV3R0020": ciscoWanTopologyCapabilityV3R0020,
       "ciscoWanTopologyCapabilityV4R0000": ciscoWanTopologyCapabilityV4R0000}
)
