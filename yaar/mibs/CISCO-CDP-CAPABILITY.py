# SNMP MIB module (CISCO-CDP-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CDP-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:09:24 2026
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

ciscoCdpCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 43)
)
if mibBuilder.loadTexts:
    ciscoCdpCapability.setRevisions(
        ("2007-07-18 00:00",
         "2006-10-26 00:00",
         "2006-02-06 00:00",
         "2005-05-24 00:00",
         "2003-09-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCdpCapability.setLastUpdated("200707180000Z")
if mibBuilder.loadTexts:
    ciscoCdpCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCdpCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCdpCapability.setDescription("The capabilities description of CISCO-CDP-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoCdpCapV12R0111bEXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 1)
)
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0111bEXCat6K.setProductRelease("""\
Cisco IOS 12.1(11b)EX on Catalyst 6000/6500

                    and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0111bEXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0111bEXCat6K.setDescription("CISCO-CDP-MIB capabilities.")

ciscoCdpCapV12R0217SXCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 2)
)
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0217SXCat6K.setProductRelease("""\
Cisco IOS 12.2(17)SX on Catalyst 6000/6500

                     and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0217SXCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0217SXCat6K.setDescription("CISCO-CDP-MIB capabilities.")

ciscoCdpCapCatOSV08R0101Cat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 3)
)
if mibBuilder.loadTexts:
    ciscoCdpCapCatOSV08R0101Cat6K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500

                     and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoCdpCapCatOSV08R0101Cat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapCatOSV08R0101Cat6K.setDescription("CISCO-CDP-MIB capabilities.")

ciscoCdpCapCatOSV08R0101Cat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 4)
)
if mibBuilder.loadTexts:
    ciscoCdpCapCatOSV08R0101Cat4K.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 4000 series

                     devices.""")
if mibBuilder.loadTexts:
    ciscoCdpCapCatOSV08R0101Cat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapCatOSV08R0101Cat4K.setDescription("CISCO-CDP-MIB capabilities.")

ciscoCdpCapSanOSV03R0001 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 5)
)
if mibBuilder.loadTexts:
    ciscoCdpCapSanOSV03R0001.setProductRelease("Cisco SAN-OS 3.0(1) on MDS platform.")
if mibBuilder.loadTexts:
    ciscoCdpCapSanOSV03R0001.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapSanOSV03R0001.setDescription("CISCO-CDP-MIB capabilities.")

ciscoCdpCapIOSXRV2R0CRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 6)
)
if mibBuilder.loadTexts:
    ciscoCdpCapIOSXRV2R0CRS1.setProductRelease("Cisco IOS XR 2.0 for CRS-1")
if mibBuilder.loadTexts:
    ciscoCdpCapIOSXRV2R0CRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapIOSXRV2R0CRS1.setDescription("CISCO-CDP-MIB capabilities for IOS XR release 2.0")

ciscoCdpCapCTSV100 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 7)
)
if mibBuilder.loadTexts:
    ciscoCdpCapCTSV100.setProductRelease("Cisco TelePresence System (CTS) 1.0.0.")
if mibBuilder.loadTexts:
    ciscoCdpCapCTSV100.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapCTSV100.setDescription("CISCO-CDP-MIB capabilities for CTS 1.0.0")

ciscoCdpCapCTMV1000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 8)
)
if mibBuilder.loadTexts:
    ciscoCdpCapCTMV1000.setProductRelease("Cisco TelePresence Manager (CTM) 1.0.0.0.")
if mibBuilder.loadTexts:
    ciscoCdpCapCTMV1000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapCTMV1000.setDescription("CISCO-CDP-MIB capabilities for CTM 1.0.0.0")

ciscoCdpCapV12R0233SXHPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 43, 9)
)
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0233SXHPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500 
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0233SXHPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCdpCapV12R0233SXHPCat6K.setDescription("CISCO-CDP-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CDP-CAPABILITY",
    **{"ciscoCdpCapability": ciscoCdpCapability,
       "ciscoCdpCapV12R0111bEXCat6K": ciscoCdpCapV12R0111bEXCat6K,
       "ciscoCdpCapV12R0217SXCat6K": ciscoCdpCapV12R0217SXCat6K,
       "ciscoCdpCapCatOSV08R0101Cat6K": ciscoCdpCapCatOSV08R0101Cat6K,
       "ciscoCdpCapCatOSV08R0101Cat4K": ciscoCdpCapCatOSV08R0101Cat4K,
       "ciscoCdpCapSanOSV03R0001": ciscoCdpCapSanOSV03R0001,
       "ciscoCdpCapIOSXRV2R0CRS1": ciscoCdpCapIOSXRV2R0CRS1,
       "ciscoCdpCapCTSV100": ciscoCdpCapCTSV100,
       "ciscoCdpCapCTMV1000": ciscoCdpCapCTMV1000,
       "ciscoCdpCapV12R0233SXHPCat6K": ciscoCdpCapV12R0233SXHPCat6K}
)
