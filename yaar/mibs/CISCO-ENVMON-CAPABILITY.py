# SNMP MIB module (CISCO-ENVMON-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENVMON-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:16:10 2026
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

ciscoEnvMonCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 33)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapability.setRevisions(
        ("2009-12-16 00:00",
         "2009-01-05 00:00",
         "2007-05-18 00:00",
         "2006-12-12 00:00",
         "2006-07-19 00:00",
         "2006-04-19 00:00",
         "2004-12-16 01:00",
         "2004-03-26 00:00",
         "1996-11-12 00:00",
         "1995-01-23 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapability.setLastUpdated("200912160000Z")
if mibBuilder.loadTexts:
    ciscoEnvMonCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEnvMonCapability.setDescription("Agent capabilities for CISCO-ENVMON-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoEnvMonCapabilityV10R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 1)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityV10R03.setProductRelease("Cisco IOS 10.3")
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityV10R03.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityV10R03.setDescription("Cisco Environmental Monitor MIB capabilities")

ciscoEnvMonCapabilityV11R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 2)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityV11R02.setProductRelease("Cisco IOS 11.2 on mid-range platforms C3600.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityV11R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityV11R02.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapCatOSV08R0101Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 3)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapCatOSV08R0101Cat6k.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                          and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoEnvMonCapCatOSV08R0101Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapCatOSV08R0101Cat6k.setDescription("CISCO-ENVMON-MIB capabilities.")

ciscoEnvMonCapCatOSV08R0101Cat4k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 4)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapCatOSV08R0101Cat4k.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 4000/4500
                          series devices.""")
if mibBuilder.loadTexts:
    ciscoEnvMonCapCatOSV08R0101Cat4k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapCatOSV08R0101Cat4k.setDescription("CISCO-ENVMON-MIB capabilities.")

ciscoEnvMonCapV12R0119ECat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 5)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R0119ECat6K.setProductRelease("""\
Cisco IOS 12.1(19E) on Catalyst 6000/6500
                       and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R0119ECat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R0119ECat6K.setDescription("CISCO-ENVMON-MIB capabilities.")

ciscoEnvMonCapV12R04TP37xx = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 6)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP37xx.setProductRelease("Cisco IOS 12.4T on c37xx devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP37xx.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP37xx.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TP28xx = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 7)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP28xx.setProductRelease("Cisco IOS 12.4T on c28xx devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP28xx.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP28xx.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TP26xx = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 8)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP26xx.setProductRelease("Cisco IOS 12.4T on c26xx devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP26xx.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP26xx.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TPIAD243x = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 9)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TPIAD243x.setProductRelease("Cisco IOS 12.4T on IAD243x devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TPIAD243x.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TPIAD243x.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TPVG224 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 10)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TPVG224.setProductRelease("Cisco IOS 12.4T on VG224 devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TPVG224.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TPVG224.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TP3825 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 11)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP3825.setProductRelease("Cisco IOS 12.4T on c3825 devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP3825.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP3825.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TP3845 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 12)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP3845.setProductRelease("Cisco IOS 12.4T on c3845 devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP3845.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP3845.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R04TP2691 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 13)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP2691.setProductRelease("Cisco IOS 12.4T on c2691 devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP2691.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R04TP2691.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TPMARS = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 14)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TPMARS.setProductRelease("Cisco IOS 12.5T on MARS devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TPMARS.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TPMARS.setDescription("Cisco Environmental Monitor MIB capabilities for 26xx, 28xx, 37xx, 38xx, IAD243x and VG224 platforms.")

ciscoEnvMonCapV12R05TP180x = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 15)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP180x.setProductRelease("Cisco IOS 12.5T on 180x PCBU devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP180x.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP180x.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TP181x = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 16)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP181x.setProductRelease("Cisco IOS 12.5T on 181x PCBU devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP181x.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP181x.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TP1841 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 17)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP1841.setProductRelease("Cisco IOS 12.5T on 1841 & 2801 PCBU devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP1841.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP1841.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TP28xx = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 18)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP28xx.setProductRelease("Cisco IOS 12.5T on c28xx devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP28xx.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP28xx.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TP3825 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 19)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP3825.setProductRelease("Cisco IOS 12.5T on c3825 devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP3825.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP3825.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TP3845 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 20)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP3845.setProductRelease("Cisco IOS 12.5T on c3845 devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP3845.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP3845.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapV12R05TP1841Rev1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 21)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP1841Rev1.setProductRelease("Cisco IOS 12.5T on 1841 and 2801 PCBU devices.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP1841Rev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapV12R05TP1841Rev1.setDescription("Cisco Environmental Monitor MIB capabilities.")

ciscoEnvMonCapabilityCTSV140 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 22)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityCTSV140.setProductRelease("Cisco TelePresence System (CTS) 1.4.0.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityCTSV140.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityCTSV140.setDescription("Agent capabilities for CISCO-ENVMON-MIB.")

ciscoEnvMonCapabilityWLCV70 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 33, 23)
)
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityWLCV70.setProductRelease("Cisco Wireless LAN Controller version 7.0.")
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityWLCV70.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEnvMonCapabilityWLCV70.setDescription("Agent capabilities for CISCO-ENVMON-MIB.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENVMON-CAPABILITY",
    **{"ciscoEnvMonCapability": ciscoEnvMonCapability,
       "ciscoEnvMonCapabilityV10R03": ciscoEnvMonCapabilityV10R03,
       "ciscoEnvMonCapabilityV11R02": ciscoEnvMonCapabilityV11R02,
       "ciscoEnvMonCapCatOSV08R0101Cat6k": ciscoEnvMonCapCatOSV08R0101Cat6k,
       "ciscoEnvMonCapCatOSV08R0101Cat4k": ciscoEnvMonCapCatOSV08R0101Cat4k,
       "ciscoEnvMonCapV12R0119ECat6K": ciscoEnvMonCapV12R0119ECat6K,
       "ciscoEnvMonCapV12R04TP37xx": ciscoEnvMonCapV12R04TP37xx,
       "ciscoEnvMonCapV12R04TP28xx": ciscoEnvMonCapV12R04TP28xx,
       "ciscoEnvMonCapV12R04TP26xx": ciscoEnvMonCapV12R04TP26xx,
       "ciscoEnvMonCapV12R04TPIAD243x": ciscoEnvMonCapV12R04TPIAD243x,
       "ciscoEnvMonCapV12R04TPVG224": ciscoEnvMonCapV12R04TPVG224,
       "ciscoEnvMonCapV12R04TP3825": ciscoEnvMonCapV12R04TP3825,
       "ciscoEnvMonCapV12R04TP3845": ciscoEnvMonCapV12R04TP3845,
       "ciscoEnvMonCapV12R04TP2691": ciscoEnvMonCapV12R04TP2691,
       "ciscoEnvMonCapV12R05TPMARS": ciscoEnvMonCapV12R05TPMARS,
       "ciscoEnvMonCapV12R05TP180x": ciscoEnvMonCapV12R05TP180x,
       "ciscoEnvMonCapV12R05TP181x": ciscoEnvMonCapV12R05TP181x,
       "ciscoEnvMonCapV12R05TP1841": ciscoEnvMonCapV12R05TP1841,
       "ciscoEnvMonCapV12R05TP28xx": ciscoEnvMonCapV12R05TP28xx,
       "ciscoEnvMonCapV12R05TP3825": ciscoEnvMonCapV12R05TP3825,
       "ciscoEnvMonCapV12R05TP3845": ciscoEnvMonCapV12R05TP3845,
       "ciscoEnvMonCapV12R05TP1841Rev1": ciscoEnvMonCapV12R05TP1841Rev1,
       "ciscoEnvMonCapabilityCTSV140": ciscoEnvMonCapabilityCTSV140,
       "ciscoEnvMonCapabilityWLCV70": ciscoEnvMonCapabilityWLCV70}
)
