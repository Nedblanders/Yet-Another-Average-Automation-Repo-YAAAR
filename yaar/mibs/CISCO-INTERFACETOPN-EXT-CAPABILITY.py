# SNMP MIB module (CISCO-INTERFACETOPN-EXT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-INTERFACETOPN-EXT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:12 2026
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

ciscoTopNExtCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 543)
)
if mibBuilder.loadTexts:
    ciscoTopNExtCapability.setRevisions(
        ("2012-09-07 01:00",
         "2007-07-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTopNExtCapability.setLastUpdated("201209070100Z")
if mibBuilder.loadTexts:
    ciscoTopNExtCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTopNExtCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTopNExtCapability.setDescription("The capabilities description of CISCO-INTERFACETOPN-EXT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoTopNExtCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 543, 1)
)
if mibBuilder.loadTexts:
    ciscoTopNExtCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoTopNExtCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTopNExtCapV12R0233SXHPCat6k.setDescription("CISCO-INTERFACETOPN-EXT-MIB capabilities.")

ciscoTopNExtCapV15R0001SY1PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 543, 2)
)
if mibBuilder.loadTexts:
    ciscoTopNExtCapV15R0001SY1PCat6K.setProductRelease("""\
Cisco IOS 15.0(1)SY1 on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoTopNExtCapV15R0001SY1PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTopNExtCapV15R0001SY1PCat6K.setDescription("CISCO-INTERFACETOPN-EXT-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-INTERFACETOPN-EXT-CAPABILITY",
    **{"ciscoTopNExtCapability": ciscoTopNExtCapability,
       "ciscoTopNExtCapV12R0233SXHPCat6k": ciscoTopNExtCapV12R0233SXHPCat6k,
       "ciscoTopNExtCapV15R0001SY1PCat6K": ciscoTopNExtCapV15R0001SY1PCat6K}
)
