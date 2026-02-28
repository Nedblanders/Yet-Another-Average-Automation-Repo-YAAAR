# SNMP MIB module (CISCO-GTP-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GTP-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:26 2026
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

ciscoGtpCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 263)
)
if mibBuilder.loadTexts:
    ciscoGtpCapability.setRevisions(
        ("2003-04-02 09:00",
         "2002-03-21 16:00")
    )
if mibBuilder.loadTexts:
    ciscoGtpCapability.setLastUpdated("200304020900Z")
if mibBuilder.loadTexts:
    ciscoGtpCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGtpCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGtpCapability.setDescription("Agent capabilities for CISCO-GTP-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cGtpCapabilityV12R02Rev08YD = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 263, 1)
)
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YD.setProductRelease("Cisco IOS 12.2(8)YD")
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YD.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YD.setDescription("CISCO GTP MIB capabilities")

cGtpCapabilityV12R02Rev08YY = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 263, 2)
)
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YY.setProductRelease("Cisco IOS 12.2(8)YY")
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YY.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YY.setDescription("CISCO GTP MIB capabilities for GGSN R3.1.")

cGtpCapabilityV12R02Rev08YW = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 263, 3)
)
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YW.setProductRelease("Cisco IOS 12.2(8)YW")
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YW.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cGtpCapabilityV12R02Rev08YW.setDescription("CISCO GTP MIB capabilities for GGSN R4.0.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GTP-CAPABILITY",
    **{"ciscoGtpCapability": ciscoGtpCapability,
       "cGtpCapabilityV12R02Rev08YD": cGtpCapabilityV12R02Rev08YD,
       "cGtpCapabilityV12R02Rev08YY": cGtpCapabilityV12R02Rev08YY,
       "cGtpCapabilityV12R02Rev08YW": cGtpCapabilityV12R02Rev08YW}
)
