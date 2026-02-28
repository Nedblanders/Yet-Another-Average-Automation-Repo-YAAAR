# SNMP MIB module (CISCO-PROCESS-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PROCESS-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:56 2026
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

ciscoProcessCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 256)
)
if mibBuilder.loadTexts:
    ciscoProcessCapability.setRevisions(
        ("2013-08-29 00:00",
         "2009-03-18 00:00",
         "2008-09-15 00:00",
         "2007-11-27 00:00",
         "2007-11-22 00:00",
         "2006-03-22 00:00",
         "2006-02-21 00:00",
         "2005-12-12 00:00",
         "2004-11-05 00:00",
         "2003-08-06 00:00",
         "2001-11-20 00:00")
    )
if mibBuilder.loadTexts:
    ciscoProcessCapability.setLastUpdated("201308290000Z")
if mibBuilder.loadTexts:
    ciscoProcessCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoProcessCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoProcessCapability.setDescription("Agent capabilities for CISCO-PROCESS-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoProcessCapabilityV12R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 1)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R00.setProductRelease("Cisco IOS 12.0S")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R00.setDescription("IOS 12.0S CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityV12R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 2)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R01.setProductRelease("Cisco IOS 12.1")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R01.setDescription("IOS 12.1 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityV12R02 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 3)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R02.setProductRelease("Cisco IOS 12.2")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R02.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R02.setDescription("IOS 12.2 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapCatOSV07R0201 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 4)
)
if mibBuilder.loadTexts:
    ciscoProcessCapCatOSV07R0201.setProductRelease("Cisco CatOS 7.2(1)")
if mibBuilder.loadTexts:
    ciscoProcessCapCatOSV07R0201.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapCatOSV07R0201.setDescription("CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityV12R02S = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 5)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R02S.setProductRelease("Cisco IOS 12.2S")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R02S.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R02S.setDescription("IOS 12.2 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityV12R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 6)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R03.setProductRelease("Cisco IOS 12.3")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R03.setDescription("IOS 12.3 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityV12R03T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 7)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R03T.setProductRelease("Cisco IOS 12.3T")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R03T.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityV12R03T.setDescription("IOS 12.3T CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilitySAN3R0001 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 8)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilitySAN3R0001.setProductRelease("SAN-OS 3.0(1)")
if mibBuilder.loadTexts:
    ciscoProcessCapabilitySAN3R0001.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilitySAN3R0001.setDescription("SAN-OS 3.0(1) CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 9)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityACSWV03R000.setDescription("ACSW 3.0 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapIOSXRV2R0CRS1 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 10)
)
if mibBuilder.loadTexts:
    ciscoProcessCapIOSXRV2R0CRS1.setProductRelease("Cisco IOS XR 2.0 for CRS-1")
if mibBuilder.loadTexts:
    ciscoProcessCapIOSXRV2R0CRS1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapIOSXRV2R0CRS1.setDescription("CISCO-PROCESS-MIB capabilities for IOS XR release 2.0")

ciscoProcessCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 11)
)
if mibBuilder.loadTexts:
    ciscoProcessCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                for ACE 4710 Application Control Engine 
                Appliance""")
if mibBuilder.loadTexts:
    ciscoProcessCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapc4710aceVA1R700.setDescription("ACSW A1(7) CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityIONV12R02SXH33 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 12)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityIONV12R02SXH33.setProductRelease("Modular IOS(ION) 12.2SXH33")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityIONV12R02SXH33.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityIONV12R02SXH33.setDescription("ION 12.2SXH33 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityIOSV12R02SXH33 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 13)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityIOSV12R02SXH33.setProductRelease("Cisco IOS 12.2SXH33")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityIOSV12R02SXH33.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityIOSV12R02SXH33.setDescription("IOS 12.2SXH33 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityGssV03R00 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 14)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityGssV03R00.setProductRelease("Global Site Selector(GSS) 3.0")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityGssV03R00.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityGssV03R00.setDescription("GSS 3.0 CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityGssV03R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 15)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityGssV03R01.setProductRelease("Global Site Selector(GSS) 3.1(0)")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityGssV03R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityGssV03R01.setDescription("GSS 3.1(0) CISCO-PROCESS-MIB capabilities")

ciscoProcessCapabilityWAASV05R03 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 256, 16)
)
if mibBuilder.loadTexts:
    ciscoProcessCapabilityWAASV05R03.setProductRelease("""\
OS=WAAS
                     OSVERSION=5.3.0""")
if mibBuilder.loadTexts:
    ciscoProcessCapabilityWAASV05R03.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoProcessCapabilityWAASV05R03.setDescription("Cisco WAAS 5.3.0 CISCO-PROCESS-MIB Capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PROCESS-CAPABILITY",
    **{"ciscoProcessCapability": ciscoProcessCapability,
       "ciscoProcessCapabilityV12R00": ciscoProcessCapabilityV12R00,
       "ciscoProcessCapabilityV12R01": ciscoProcessCapabilityV12R01,
       "ciscoProcessCapabilityV12R02": ciscoProcessCapabilityV12R02,
       "ciscoProcessCapCatOSV07R0201": ciscoProcessCapCatOSV07R0201,
       "ciscoProcessCapabilityV12R02S": ciscoProcessCapabilityV12R02S,
       "ciscoProcessCapabilityV12R03": ciscoProcessCapabilityV12R03,
       "ciscoProcessCapabilityV12R03T": ciscoProcessCapabilityV12R03T,
       "ciscoProcessCapabilitySAN3R0001": ciscoProcessCapabilitySAN3R0001,
       "ciscoProcessCapabilityACSWV03R000": ciscoProcessCapabilityACSWV03R000,
       "ciscoProcessCapIOSXRV2R0CRS1": ciscoProcessCapIOSXRV2R0CRS1,
       "ciscoProcessCapc4710aceVA1R700": ciscoProcessCapc4710aceVA1R700,
       "ciscoProcessCapabilityIONV12R02SXH33": ciscoProcessCapabilityIONV12R02SXH33,
       "ciscoProcessCapabilityIOSV12R02SXH33": ciscoProcessCapabilityIOSV12R02SXH33,
       "ciscoProcessCapabilityGssV03R00": ciscoProcessCapabilityGssV03R00,
       "ciscoProcessCapabilityGssV03R01": ciscoProcessCapabilityGssV03R01,
       "ciscoProcessCapabilityWAASV05R03": ciscoProcessCapabilityWAASV05R03}
)
