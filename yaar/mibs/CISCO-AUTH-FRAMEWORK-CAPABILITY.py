# SNMP MIB module (CISCO-AUTH-FRAMEWORK-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AUTH-FRAMEWORK-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:51 2026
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

ciscoAuthFrameworkCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 573)
)
if mibBuilder.loadTexts:
    ciscoAuthFrameworkCapability.setRevisions(
        ("2012-09-04 00:00",
         "2012-04-02 00:00",
         "2011-03-29 00:00",
         "2011-03-24 00:00",
         "2010-05-06 00:00",
         "2010-04-05 00:00",
         "2010-03-09 00:00",
         "2009-05-18 00:00",
         "2008-10-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAuthFrameworkCapability.setLastUpdated("201209040000Z")
if mibBuilder.loadTexts:
    ciscoAuthFrameworkCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAuthFrameworkCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ibns@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoAuthFrameworkCapability.setDescription("The capabilities description of CISCO-AUTH-FRAMEWORK-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cafCapV12R0233SXIPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 1)
)
if mibBuilder.loadTexts:
    cafCapV12R0233SXIPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cafCapV12R0233SXIPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV12R0233SXIPCat6K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV12R0233SXI2PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 2)
)
if mibBuilder.loadTexts:
    cafCapV12R0233SXI2PCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI2 on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cafCapV12R0233SXI2PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV12R0233SXI2PCat6K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV12R0252SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 3)
)
if mibBuilder.loadTexts:
    cafCapV12R0252SGPCat4K.setProductRelease("Cisco IOS 12.2(52)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cafCapV12R0252SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV12R0252SGPCat4K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV12R0233SXI4PCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 4)
)
if mibBuilder.loadTexts:
    cafCapV12R0233SXI4PCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXI4 on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cafCapV12R0233SXI4PCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV12R0233SXI4PCat6K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV12R0254SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 5)
)
if mibBuilder.loadTexts:
    cafCapV12R0254SGPCat4K.setProductRelease("Cisco IOS 12.2(54)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cafCapV12R0254SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV12R0254SGPCat4K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV12R0233SXJPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 6)
)
if mibBuilder.loadTexts:
    cafCapV12R0233SXJPCat6K.setProductRelease("""\
Cisco IOS 12.2(33)SXJ on Catalyst 6000/6500
                     series devices.""")
if mibBuilder.loadTexts:
    cafCapV12R0233SXJPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV12R0233SXJPCat6K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV15R0002SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 7)
)
if mibBuilder.loadTexts:
    cafCapV15R0002SGPCat4K.setProductRelease("Cisco IOS 15.0(2)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cafCapV15R0002SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV15R0002SGPCat4K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV15R0101SGPCat4K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 8)
)
if mibBuilder.loadTexts:
    cafCapV15R0101SGPCat4K.setProductRelease("Cisco IOS 15.1(1)SG on Cat4K family switches.")
if mibBuilder.loadTexts:
    cafCapV15R0101SGPCat4K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV15R0101SGPCat4K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")

cafCapV15R0101SYPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 573, 9)
)
if mibBuilder.loadTexts:
    cafCapV15R0101SYPCat6K.setProductRelease("""\
Cisco IOS 15.1(1)SY on Catalyst 6000/6500
                    series devices.""")
if mibBuilder.loadTexts:
    cafCapV15R0101SYPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cafCapV15R0101SYPCat6K.setDescription("CISCO-AUTH-FRAMEWORK-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AUTH-FRAMEWORK-CAPABILITY",
    **{"ciscoAuthFrameworkCapability": ciscoAuthFrameworkCapability,
       "cafCapV12R0233SXIPCat6K": cafCapV12R0233SXIPCat6K,
       "cafCapV12R0233SXI2PCat6K": cafCapV12R0233SXI2PCat6K,
       "cafCapV12R0252SGPCat4K": cafCapV12R0252SGPCat4K,
       "cafCapV12R0233SXI4PCat6K": cafCapV12R0233SXI4PCat6K,
       "cafCapV12R0254SGPCat4K": cafCapV12R0254SGPCat4K,
       "cafCapV12R0233SXJPCat6K": cafCapV12R0233SXJPCat6K,
       "cafCapV15R0002SGPCat4K": cafCapV15R0002SGPCat4K,
       "cafCapV15R0101SGPCat4K": cafCapV15R0101SGPCat4K,
       "cafCapV15R0101SYPCat6K": cafCapV15R0101SYPCat6K}
)
