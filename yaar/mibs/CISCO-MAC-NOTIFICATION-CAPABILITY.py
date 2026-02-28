# SNMP MIB module (CISCO-MAC-NOTIFICATION-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MAC-NOTIFICATION-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:48:54 2026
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

ciscoMacNotificationCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 327)
)
if mibBuilder.loadTexts:
    ciscoMacNotificationCapability.setRevisions(
        ("2007-07-09 00:00",
         "2004-02-05 00:00",
         "2003-11-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMacNotificationCapability.setLastUpdated("200707090000Z")
if mibBuilder.loadTexts:
    ciscoMacNotificationCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMacNotificationCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMacNotificationCapability.setDescription("The capabilities description of CISCO-MAC-NOTIFICATION-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cmnCapabilityCatOSV08R0101Cat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 327, 1)
)
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0101Cat4K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 4000 series
                        devices.""")
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0101Cat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0101Cat4K.setDescription("CISCO-MAC-NOTIFICATION-MIB agent capabilities.")

cmnCapabilityCatOSV08R0101Cat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 327, 2)
)
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0101Cat6K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                        and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0101Cat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0101Cat6K.setDescription("CISCO-MAC-NOTIFICATION-MIB agent capabilities.")

cmnCapabilityV12R0217SXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 327, 3)
)
if mibBuilder.loadTexts:
    cmnCapabilityV12R0217SXCat6K.setProductRelease("""\
Cisco IOS 12.2(17)SX on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cmnCapabilityV12R0217SXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnCapabilityV12R0217SXCat6K.setDescription("CISCO-MAC-NOTIFICATION-MIB agent capabilities.")

cmnCapabilityCatOSV08R0301Cat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 327, 4)
)
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0301Cat6K.setProductRelease("""\
Cisco CatOS 8.3(1) on Catalyst 6000/6500
                        and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0301Cat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnCapabilityCatOSV08R0301Cat6K.setDescription("CISCO-MAC-NOTIFICATION-MIB agent capabilities.")

cmnCapabilityV12R0233SXHPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 327, 5)
)
if mibBuilder.loadTexts:
    cmnCapabilityV12R0233SXHPCat6K.setProductRelease("Cisco IOS 12.2(33)SXH on Catalyst 6000/6500.")
if mibBuilder.loadTexts:
    cmnCapabilityV12R0233SXHPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmnCapabilityV12R0233SXHPCat6K.setDescription("CISCO-MAC-NOTIFICATION-MIB agent capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MAC-NOTIFICATION-CAPABILITY",
    **{"ciscoMacNotificationCapability": ciscoMacNotificationCapability,
       "cmnCapabilityCatOSV08R0101Cat4K": cmnCapabilityCatOSV08R0101Cat4K,
       "cmnCapabilityCatOSV08R0101Cat6K": cmnCapabilityCatOSV08R0101Cat6K,
       "cmnCapabilityV12R0217SXCat6K": cmnCapabilityV12R0217SXCat6K,
       "cmnCapabilityCatOSV08R0301Cat6K": cmnCapabilityCatOSV08R0301Cat6K,
       "cmnCapabilityV12R0233SXHPCat6K": cmnCapabilityV12R0233SXHPCat6K}
)
