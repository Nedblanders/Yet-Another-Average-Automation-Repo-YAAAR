# SNMP MIB module (CISCO-RADIUS-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-RADIUS-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:59:38 2026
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

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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

ciscoRadiusCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 399)
)
if mibBuilder.loadTexts:
    ciscoRadiusCapability.setRevisions(
        ("2008-05-21 00:00",
         "2007-01-17 00:00",
         "2004-06-09 00:00")
    )
if mibBuilder.loadTexts:
    ciscoRadiusCapability.setLastUpdated("200805210000Z")
if mibBuilder.loadTexts:
    ciscoRadiusCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoRadiusCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoRadiusCapability.setDescription("The capabilities description of CISCO-RADIUS-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoRadiusCapCatOSV08R0401 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 399, 1)
)
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0401.setProductRelease("Cisco CatOS 8.4(1).")
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0401.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0401.setDescription("CISCO-RADIUS-MIB capabilities.")

ciscoRadiusCapCatOSV08R0601 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 399, 2)
)
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0601.setProductRelease("Cisco CatOS 8.6(1).")
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0601.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0601.setDescription("CISCO-RADIUS-MIB capabilities.")

ciscoRadiusCapCatOSV08R0701 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 399, 3)
)
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0701.setProductRelease("Cisco CatOS 8.7(1).")
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0701.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoRadiusCapCatOSV08R0701.setDescription("CISCO-RADIUS-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-RADIUS-CAPABILITY",
    **{"ciscoRadiusCapability": ciscoRadiusCapability,
       "ciscoRadiusCapCatOSV08R0401": ciscoRadiusCapCatOSV08R0401,
       "ciscoRadiusCapCatOSV08R0601": ciscoRadiusCapCatOSV08R0601,
       "ciscoRadiusCapCatOSV08R0701": ciscoRadiusCapCatOSV08R0701}
)
