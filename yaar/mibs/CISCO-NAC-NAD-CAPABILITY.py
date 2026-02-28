# SNMP MIB module (CISCO-NAC-NAD-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NAC-NAD-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:29 2026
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

(InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddressType",
    "InetPortNumber")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoNacNadCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 440)
)
if mibBuilder.loadTexts:
    ciscoNacNadCapability.setRevisions(
        ("2008-11-10 00:00",
         "2008-07-17 00:00",
         "2006-12-12 00:00",
         "2005-07-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNacNadCapability.setLastUpdated("200811100000Z")
if mibBuilder.loadTexts:
    ciscoNacNadCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNacNadCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-nac@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNacNadCapability.setDescription("The capabilities description of CISCO-NAC-NAD-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoNacNadCapCatOSV08R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 440, 1)
)
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0501.setProductRelease("""\
Cisco CatOS 8.5(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0501.setDescription("CISCO-NAC-NAD-MIB capabilities.")

ciscoNacNadCapCatOSV08R0601 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 440, 2)
)
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0601.setProductRelease("Cisco CatOS 8.6(1).")
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0601.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0601.setDescription("CISCO-NAC-NAD-MIB capabilities.")

ciscoNacNadCapCatOSV08R0701 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 440, 3)
)
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0701.setProductRelease("Cisco CatOS 8.7(1).")
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0701.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNacNadCapCatOSV08R0701.setDescription("CISCO-NAC-NAD-MIB capabilities.")

ciscoNacNadCapV12R0246SECat3k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 440, 4)
)
if mibBuilder.loadTexts:
    ciscoNacNadCapV12R0246SECat3k.setProductRelease("Cisco IOS 12.2(46)SE on Catalyst 3750.")
if mibBuilder.loadTexts:
    ciscoNacNadCapV12R0246SECat3k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNacNadCapV12R0246SECat3k.setDescription("CISCO-NAC-NAD-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NAC-NAD-CAPABILITY",
    **{"ciscoNacNadCapability": ciscoNacNadCapability,
       "ciscoNacNadCapCatOSV08R0501": ciscoNacNadCapCatOSV08R0501,
       "ciscoNacNadCapCatOSV08R0601": ciscoNacNadCapCatOSV08R0601,
       "ciscoNacNadCapCatOSV08R0701": ciscoNacNadCapCatOSV08R0701,
       "ciscoNacNadCapV12R0246SECat3k": ciscoNacNadCapV12R0246SECat3k}
)
