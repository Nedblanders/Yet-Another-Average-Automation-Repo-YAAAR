# SNMP MIB module (CISCO-BRIDGE-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BRIDGE-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:13 2026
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

ciscoBridgeCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 106)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapability.setRevisions(
        ("2014-09-18 00:00",
         "2013-07-16 00:00",
         "2011-07-26 00:00",
         "2010-12-01 00:00",
         "2010-11-18 00:00",
         "2010-09-09 00:00",
         "2010-06-10 00:00",
         "2010-03-02 00:00",
         "2007-03-28 00:00",
         "2006-06-12 00:00",
         "1994-08-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapability.setLastUpdated("201409180000Z")
if mibBuilder.loadTexts:
    ciscoBridgeCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBridgeCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoBridgeCapability.setDescription("The capabilities description of BRIDGE-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoBridgeCapCatOSV08R0601 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 2)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapCatOSV08R0601.setProductRelease("""\
Cisco CatOS 8.6(1) on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapCatOSV08R0601.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapCatOSV08R0601.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapV12R0233SXHPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 3)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R0233SXHPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXH on Catalyst 6000/6500
                         series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R0233SXHPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R0233SXHPCat6K.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapNxOSV04R0201N0101PN5k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 4)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV04R0201N0101PN5k.setProductRelease("""\
Cisco NX-OS 4.2(1)N1(1) on Nexus 5000
                         series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV04R0201N0101PN5k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV04R0201N0101PN5k.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapNxOSV05R0002PN7k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 5)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0002PN7k.setProductRelease("""\
Cisco NX-OS 5.0(2) on Nexus 7000
                         series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0002PN7k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0002PN7k.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapV12R2SEPCat3K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 6)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R2SEPCat3K.setProductRelease("""\
Cisco IOS 12.2SE on Catalyst 3K
                        series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R2SEPCat3K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R2SEPCat3K.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapNxOSV05R0101PN7k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 7)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0101PN7k.setProductRelease("""\
Cisco NX-OS 5.1(1) on Nexus 7000
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0101PN7k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0101PN7k.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapV12R4SEPC1861 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 8)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R4SEPC1861.setProductRelease("""\
OS=IOS
                     OSVERSION=Cisco IOS 12.4,15.1T
                     PLATFORM=c1861""")
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R4SEPC1861.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapV12R4SEPC1861.setDescription("BRIDGE-MIB capabilities")

ciscoBridgeCapNxOSV05R0201PN7k = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 9)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0201PN7k.setProductRelease("""\
Cisco NX-OS 5.2(1) on Nexus 7000
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0201PN7k.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV05R0201PN7k.setDescription("BRIDGE-MIB capabilities.")

ciscoBridgeCapNxOSV06R0201PMds = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 106, 10)
)
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV06R0201PMds.setProductRelease("""\
Cisco NX-OS 6.2(1) on MDS 9700
                    series devices.""")
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV06R0201PMds.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoBridgeCapNxOSV06R0201PMds.setDescription("BRIDGE-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BRIDGE-CAPABILITY",
    **{"ciscoBridgeCapability": ciscoBridgeCapability,
       "ciscoBridgeCapCatOSV08R0601": ciscoBridgeCapCatOSV08R0601,
       "ciscoBridgeCapV12R0233SXHPCat6K": ciscoBridgeCapV12R0233SXHPCat6K,
       "ciscoBridgeCapNxOSV04R0201N0101PN5k": ciscoBridgeCapNxOSV04R0201N0101PN5k,
       "ciscoBridgeCapNxOSV05R0002PN7k": ciscoBridgeCapNxOSV05R0002PN7k,
       "ciscoBridgeCapV12R2SEPCat3K": ciscoBridgeCapV12R2SEPCat3K,
       "ciscoBridgeCapNxOSV05R0101PN7k": ciscoBridgeCapNxOSV05R0101PN7k,
       "ciscoBridgeCapV12R4SEPC1861": ciscoBridgeCapV12R4SEPC1861,
       "ciscoBridgeCapNxOSV05R0201PN7k": ciscoBridgeCapNxOSV05R0201PN7k,
       "ciscoBridgeCapNxOSV06R0201PMds": ciscoBridgeCapNxOSV06R0201PMds}
)
