# SNMP MIB module (CISCO-L2-TUNNEL-CONFIG-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L2-TUNNEL-CONFIG-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:34 2026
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

ciscoL2TunnelConfigCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 334)
)
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigCapability.setRevisions(
        ("2010-05-14 00:00",
         "2008-10-27 00:00",
         "2007-07-09 00:00",
         "2005-07-05 00:00",
         "2004-06-21 00:00",
         "2003-08-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigCapability.setLastUpdated("201005140000Z")
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoL2TunnelConfigCapability.setDescription("The capabilities description of CISCO-L2-TUNNEL-CONFIG-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cL2TunConfCapCatOSV07R0501Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 1)
)
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV07R0501Cat6k.setProductRelease("""\
Cisco CatOS 7.5(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV07R0501Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV07R0501Cat6k.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")

cL2TunnelConfigCapV12R0214SX = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 2)
)
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0214SX.setProductRelease("""\
Cisco IOS 12.2(14)SX on Catalyst 6000/6500
                          and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0214SX.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0214SX.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")

cL2TunConfCapCatOSV08R0401 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 3)
)
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV08R0401.setProductRelease("Cisco CatOS 8.4(1).")
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV08R0401.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV08R0401.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")

cL2TunConfCapCatOSV08R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 4)
)
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV08R0501.setProductRelease("Cisco CatOS 8.5(1).")
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV08R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunConfCapCatOSV08R0501.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")

cL2TunnelConfigCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 5)
)
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0233SXHPCat6k.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")

cL2TunnelConfigCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 6)
)
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0233SXIPCat6K.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")

cL2TunnelConfigCapV12R0254SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 334, 7)
)
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0254SGPCat4K.setProductRelease("""\
Cisco IOS 12.2(54)SG on CAT4K family switches,
                    except LAN Base images.""")
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0254SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL2TunnelConfigCapV12R0254SGPCat4K.setDescription("CISCO-L2-TUNNEL-CONFIG-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L2-TUNNEL-CONFIG-CAPABILITY",
    **{"ciscoL2TunnelConfigCapability": ciscoL2TunnelConfigCapability,
       "cL2TunConfCapCatOSV07R0501Cat6k": cL2TunConfCapCatOSV07R0501Cat6k,
       "cL2TunnelConfigCapV12R0214SX": cL2TunnelConfigCapV12R0214SX,
       "cL2TunConfCapCatOSV08R0401": cL2TunConfCapCatOSV08R0401,
       "cL2TunConfCapCatOSV08R0501": cL2TunConfCapCatOSV08R0501,
       "cL2TunnelConfigCapV12R0233SXHPCat6k": cL2TunnelConfigCapV12R0233SXHPCat6k,
       "cL2TunnelConfigCapV12R0233SXIPCat6K": cL2TunnelConfigCapV12R0233SXIPCat6K,
       "cL2TunnelConfigCapV12R0254SGPCat4K": cL2TunnelConfigCapV12R0254SGPCat4K}
)
