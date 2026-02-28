# SNMP MIB module (CISCO-CALLHOME-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CALLHOME-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:28 2026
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

(CallHomeTransportMethod,) = mibBuilder.importSymbols(
    "CISCO-CALLHOME-MIB",
    "CallHomeTransportMethod")

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(CiscoURLString,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoURLString")

(InetAddress,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCallHomeCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 355)
)
if mibBuilder.loadTexts:
    ciscoCallHomeCapability.setRevisions(
        ("2012-12-05 00:00",
         "2011-04-14 00:00",
         "2010-11-10 00:00",
         "2009-07-10 00:00",
         "2009-06-17 00:00",
         "2009-05-07 00:00",
         "2008-10-27 00:00",
         "2007-07-30 00:00",
         "2006-05-10 00:00",
         "2004-09-20 00:00",
         "2004-03-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoCallHomeCapability.setLastUpdated("201212050000Z")
if mibBuilder.loadTexts:
    ciscoCallHomeCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCallHomeCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCallHomeCapability.setDescription("The capabilities description of CISCO-CALLHOME-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cCallHomeCapCatOSV08R0101Cat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 1)
)
if mibBuilder.loadTexts:
    cCallHomeCapCatOSV08R0101Cat6k.setProductRelease("""\
Cisco CatOS 8.1(1) on Catalyst 6000/6500
                          and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapCatOSV08R0101Cat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapCatOSV08R0101Cat6k.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapSanOSV20R1MDS9000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 2)
)
if mibBuilder.loadTexts:
    cCallHomeCapSanOSV20R1MDS9000.setProductRelease("""\
Cisco SanOS 2.0(1) on Cisco MDS 9000 series 
                     devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapSanOSV20R1MDS9000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapSanOSV20R1MDS9000.setDescription("Cisco CallHome MIB capabilities")

cCallHomeCapSanOSV30R1MDS9000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 3)
)
if mibBuilder.loadTexts:
    cCallHomeCapSanOSV30R1MDS9000.setProductRelease("""\
Cisco SanOS 3.0(1) on Cisco MDS 9000 series 
                     devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapSanOSV30R1MDS9000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapSanOSV30R1MDS9000.setDescription("Cisco CallHome MIB capabilities")

cCallHomeCapV12R0233SXHPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 4)
)
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXHPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXHPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXHPCat6k.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapV12R0233SXIPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 5)
)
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXIPCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXIPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXIPCat6k.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapV12R0252SGPCat4k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 6)
)
if mibBuilder.loadTexts:
    cCallHomeCapV12R0252SGPCat4k.setProductRelease("""\
Cisco IOS 12.2(52)SG on Catalyst 4000 family
                    switches, except LAN Base images.""")
if mibBuilder.loadTexts:
    cCallHomeCapV12R0252SGPCat4k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV12R0252SGPCat4k.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapV12R0233SXI2PCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 7)
)
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXI2PCat6k.setProductRelease("""\
Cisco IOS 12.2(33)SXI2 on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXI2PCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV12R0233SXI2PCat6k.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapV12R0250SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 8)
)
if mibBuilder.loadTexts:
    cCallHomeCapV12R0250SYPCat6k.setProductRelease("""\
Cisco IOS 12.2(50)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapV12R0250SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV12R0250SYPCat6k.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapV15R0002SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 9)
)
if mibBuilder.loadTexts:
    cCallHomeCapV15R0002SGPCat4K.setProductRelease("""\
Cisco IOS 15.0(2)SG on Catalyst 4000 family
                    switches, except LAN Base images.""")
if mibBuilder.loadTexts:
    cCallHomeCapV15R0002SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV15R0002SGPCat4K.setDescription("CISCO-CALLHOME-MIB capabilities.")

cCallHomeCapV15R0101SYPCat6k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 355, 10)
)
if mibBuilder.loadTexts:
    cCallHomeCapV15R0101SYPCat6k.setProductRelease("""\
Cisco IOS 15.1(1)SY on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cCallHomeCapV15R0101SYPCat6k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cCallHomeCapV15R0101SYPCat6k.setDescription("CISCO-CALLHOME-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CALLHOME-CAPABILITY",
    **{"ciscoCallHomeCapability": ciscoCallHomeCapability,
       "cCallHomeCapCatOSV08R0101Cat6k": cCallHomeCapCatOSV08R0101Cat6k,
       "cCallHomeCapSanOSV20R1MDS9000": cCallHomeCapSanOSV20R1MDS9000,
       "cCallHomeCapSanOSV30R1MDS9000": cCallHomeCapSanOSV30R1MDS9000,
       "cCallHomeCapV12R0233SXHPCat6k": cCallHomeCapV12R0233SXHPCat6k,
       "cCallHomeCapV12R0233SXIPCat6k": cCallHomeCapV12R0233SXIPCat6k,
       "cCallHomeCapV12R0252SGPCat4k": cCallHomeCapV12R0252SGPCat4k,
       "cCallHomeCapV12R0233SXI2PCat6k": cCallHomeCapV12R0233SXI2PCat6k,
       "cCallHomeCapV12R0250SYPCat6k": cCallHomeCapV12R0250SYPCat6k,
       "cCallHomeCapV15R0002SGPCat4K": cCallHomeCapV15R0002SGPCat4K,
       "cCallHomeCapV15R0101SYPCat6k": cCallHomeCapV15R0101SYPCat6k}
)
