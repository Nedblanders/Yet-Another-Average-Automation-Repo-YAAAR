# SNMP MIB module (CISCO-CABLE-WIDEBAND-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CABLE-WIDEBAND-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:04 2026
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

(InetAddressType,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressType")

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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCableWidebandCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 520)
)
if mibBuilder.loadTexts:
    ciscoCableWidebandCapability.setRevisions(
        ("2010-06-09 00:00",
         "2006-09-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandCapability.setLastUpdated("201006090000Z")
if mibBuilder.loadTexts:
    ciscoCableWidebandCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCableWidebandCapability.setContactInfo("Cisco Systems Customer Service Postal: Cisco Systems 170 West Tasman Drive San Jose, CA 95134 U.S.A. Phone: +1 800 553-NETS E-mail: cs-ubr@cisco.com")
if mibBuilder.loadTexts:
    ciscoCableWidebandCapability.setDescription("Agent capabilities for CISCO-CABLE-WIDEBAND-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoCableWidebandCapabilityV12R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 520, 1)
)
if mibBuilder.loadTexts:
    ciscoCableWidebandCapabilityV12R00.setProductRelease("Cisco IOS 12.3BC")
if mibBuilder.loadTexts:
    ciscoCableWidebandCapabilityV12R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandCapabilityV12R00.setDescription("Cisco Cable Wideband MIB capabilities.")

ciscoCableWidebandCapabilityV122R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 520, 2)
)
if mibBuilder.loadTexts:
    ciscoCableWidebandCapabilityV122R00.setProductRelease("Cisco IOS 12.2S")
if mibBuilder.loadTexts:
    ciscoCableWidebandCapabilityV122R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCableWidebandCapabilityV122R00.setDescription("Cisco Cable Wideband MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CABLE-WIDEBAND-CAPABILITY",
    **{"ciscoCableWidebandCapability": ciscoCableWidebandCapability,
       "ciscoCableWidebandCapabilityV12R00": ciscoCableWidebandCapabilityV12R00,
       "ciscoCableWidebandCapabilityV122R00": ciscoCableWidebandCapabilityV122R00}
)
