# SNMP MIB module (CISCO-IEEE8023-LAG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IEEE8023-LAG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:31:51 2026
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

ciscoIeee8023LagCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 337)
)
if mibBuilder.loadTexts:
    ciscoIeee8023LagCapability.setRevisions(
        ("2006-04-19 00:00",
         "2004-02-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIeee8023LagCapability.setLastUpdated("200604190000Z")
if mibBuilder.loadTexts:
    ciscoIeee8023LagCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIeee8023LagCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIeee8023LagCapability.setDescription("The capabilities description of IEEE8023-LAG-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cIeee8023LagCapV12R0111bEXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 337, 1)
)
if mibBuilder.loadTexts:
    cIeee8023LagCapV12R0111bEXCat6K.setProductRelease("""\
Cisco IOS 12.1(11b)EX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cIeee8023LagCapV12R0111bEXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIeee8023LagCapV12R0111bEXCat6K.setDescription("IEEE8023-LAG-MIB capabilities.")

cIeee8023LagCapV12R0214SXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 337, 2)
)
if mibBuilder.loadTexts:
    cIeee8023LagCapV12R0214SXCat6K.setProductRelease("""\
Cisco IOS 12.2(14)SX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cIeee8023LagCapV12R0214SXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIeee8023LagCapV12R0214SXCat6K.setDescription("IEEE8023-LAG-MIB capabilities.")

cIeee8023LagCapCatOSV08R0101 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 337, 3)
)
if mibBuilder.loadTexts:
    cIeee8023LagCapCatOSV08R0101.setProductRelease("Cisco CatOS 8.1(1).")
if mibBuilder.loadTexts:
    cIeee8023LagCapCatOSV08R0101.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIeee8023LagCapCatOSV08R0101.setDescription("IEEE8023-LAG-MIB capabilities.")

cIeee8023LagCapCatOSV08R0601 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 337, 4)
)
if mibBuilder.loadTexts:
    cIeee8023LagCapCatOSV08R0601.setProductRelease("Cisco CatOS 8.6(1).")
if mibBuilder.loadTexts:
    cIeee8023LagCapCatOSV08R0601.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cIeee8023LagCapCatOSV08R0601.setDescription("IEEE8023-LAG-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IEEE8023-LAG-CAPABILITY",
    **{"ciscoIeee8023LagCapability": ciscoIeee8023LagCapability,
       "cIeee8023LagCapV12R0111bEXCat6K": cIeee8023LagCapV12R0111bEXCat6K,
       "cIeee8023LagCapV12R0214SXCat6K": cIeee8023LagCapV12R0214SXCat6K,
       "cIeee8023LagCapCatOSV08R0101": cIeee8023LagCapCatOSV08R0101,
       "cIeee8023LagCapCatOSV08R0601": cIeee8023LagCapCatOSV08R0601}
)
