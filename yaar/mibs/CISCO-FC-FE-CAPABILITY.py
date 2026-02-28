# SNMP MIB module (CISCO-FC-FE-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FC-FE-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:17:45 2026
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

(CiscoMilliSeconds,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoMilliSeconds")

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

ciscoFcFeCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 627)
)
if mibBuilder.loadTexts:
    ciscoFcFeCapability.setRevisions(
        ("2015-06-23 00:00",
         "2005-05-24 00:00")
    )
if mibBuilder.loadTexts:
    ciscoFcFeCapability.setLastUpdated("201506230000Z")
if mibBuilder.loadTexts:
    ciscoFcFeCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFcFeCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoFcFeCapability.setDescription("Agent capabilities for the CISCO-FC-FE-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoFcFeCapabilityMDS3R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 627, 1)
)
if mibBuilder.loadTexts:
    ciscoFcFeCapabilityMDS3R0.setProductRelease("Cisco MDS 3.0(1)")
if mibBuilder.loadTexts:
    ciscoFcFeCapabilityMDS3R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFcFeCapabilityMDS3R0.setDescription("Cisco FC FE MIB capabilities.")

ciscoFcFeCapabilityV06R0213PMds = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 627, 2)
)
if mibBuilder.loadTexts:
    ciscoFcFeCapabilityV06R0213PMds.setProductRelease("Cisco NX-OS 6.2(13) on MDS series devices.")
if mibBuilder.loadTexts:
    ciscoFcFeCapabilityV06R0213PMds.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFcFeCapabilityV06R0213PMds.setDescription("CISCO-FC-FE-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FC-FE-CAPABILITY",
    **{"ciscoFcFeCapability": ciscoFcFeCapability,
       "ciscoFcFeCapabilityMDS3R0": ciscoFcFeCapabilityMDS3R0,
       "ciscoFcFeCapabilityV06R0213PMds": ciscoFcFeCapabilityV06R0213PMds}
)
