# SNMP MIB module (CISCO-DIGITAL-MEDIA-SYSTEMS-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DIGITAL-MEDIA-SYSTEMS-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:55 2026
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

ciscoDigitalMediaSystemsCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 570)
)
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapability.setRevisions(
        ("2008-06-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapability.setLastUpdated("200806040000Z")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-dms@cisco.com")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapability.setDescription("The agent capabilities for CISCO-DIGITAL-MEDIA-SYSTEMS-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoDigitalMediaSystemsCapabilityV5R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 570, 1)
)
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapabilityV5R00.setProductRelease("DMS Release 5.0.0")
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapabilityV5R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDigitalMediaSystemsCapabilityV5R00.setDescription("Agent capabilities for DMS in Release 5.0.0.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DIGITAL-MEDIA-SYSTEMS-CAPABILITY",
    **{"ciscoDigitalMediaSystemsCapability": ciscoDigitalMediaSystemsCapability,
       "ciscoDigitalMediaSystemsCapabilityV5R00": ciscoDigitalMediaSystemsCapabilityV5R00}
)
