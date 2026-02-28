# SNMP MIB module (CISCO-SYSTEM-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYSTEM-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:20 2026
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

ciscoSysExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 569)
)
if mibBuilder.loadTexts:
    ciscoSysExtCapability.setRevisions(
        ("2008-08-19 00:00",
         "2005-09-23 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSysExtCapability.setLastUpdated("200808190000Z")
if mibBuilder.loadTexts:
    ciscoSysExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSysExtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoSysExtCapability.setDescription("Agent capabilities for CISCO-SYSTEM-EXT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSysExtCapabilityMDS3R0 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 569, 1)
)
if mibBuilder.loadTexts:
    ciscoSysExtCapabilityMDS3R0.setProductRelease("Cisco MDS 3.0(1)")
if mibBuilder.loadTexts:
    ciscoSysExtCapabilityMDS3R0.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSysExtCapabilityMDS3R0.setDescription("Cisco System Extension MIB capabilities.")

ciscoSysExtCapabilityGssV02R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 569, 2)
)
if mibBuilder.loadTexts:
    ciscoSysExtCapabilityGssV02R00.setProductRelease("Global Site Selector(GSS) 2.0")
if mibBuilder.loadTexts:
    ciscoSysExtCapabilityGssV02R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSysExtCapabilityGssV02R00.setDescription("GSS 2.0 CISCO-SYSTEM-EXT-MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYSTEM-EXT-CAPABILITY",
    **{"ciscoSysExtCapability": ciscoSysExtCapability,
       "ciscoSysExtCapabilityMDS3R0": ciscoSysExtCapabilityMDS3R0,
       "ciscoSysExtCapabilityGssV02R00": ciscoSysExtCapabilityGssV02R00}
)
