# SNMP MIB module (CISCO-IKE-FLOW-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IKE-FLOW-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:32 2026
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

(cisgIpsSgProtocol,
 cisgIpsSgTunIndex) = mibBuilder.importSymbols(
    "CISCO-IPSEC-SIGNALING-MIB",
    "cisgIpsSgProtocol",
    "cisgIpsSgTunIndex")

(CIKEIsakmpDoi,
 CIPsecPhase1PeerIdentityType) = mibBuilder.importSymbols(
    "CISCO-IPSEC-TC",
    "CIKEIsakmpDoi",
    "CIPsecPhase1PeerIdentityType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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

ciscoIkeFlowExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428)
)
if mibBuilder.loadTexts:
    ciscoIkeFlowExtMIB.setRevisions(
        ("2004-09-14 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIkeFlowExtMIB.setLastUpdated("200409140000Z")
if mibBuilder.loadTexts:
    ciscoIkeFlowExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIkeFlowExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoIkeFlowExtMIB.setDescription("This MIB module is an extension to CISCO-IKE-FLOW-MIB and contains Cisco Specific extensions for monitoring IKE. It is for monitoring the structures and status of IPsec control flows based on Internet Key Exchange protocol. Acronyms The following acronyms are used in this document: Flow, Tunnel: An ISAKMP SA can be regarded as representing a flow of ISAKMP/IKE traffic. Hence an ISAKMP is referred to as a 'Phase 1 Tunnel' in this document. IPsec: Secure IP Protocol. ISAKMP: Internet Security Association and Key Management Protocol. IKE: Internet Key Exchange Protocol. FCSP: Fibre Channel Security Protocol. SA: Security Association (ref: rfc2408). Phase 2 Tunnel: AN instance of a non-ISAKMP SA bundle in which all the SA share the same proxy identifiers protect the same stream of application traffic. Such an SA bundle is termed a 'Phase 2 Tunnel'. Note that a Phase 2 tunnel may comprise different SA bundles and different number of SA bundles at different times (due to key refresh). ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIkeFlowExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIkeFlowExtMIBNotifs = _CiscoIkeFlowExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 0)
)
_CiscoIkeFlowExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIkeFlowExtMIBObjects = _CiscoIkeFlowExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1)
)
_CifeIkeGlobals_ObjectIdentity = ObjectIdentity
cifeIkeGlobals = _CifeIkeGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 1)
)


class _CifeClearAllTunnels_Type(Integer32):
    """Custom type cifeClearAllTunnels based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("clearIPSec", 2),
          ("clearFCSP", 3))
    )


_CifeClearAllTunnels_Type.__name__ = "Integer32"
_CifeClearAllTunnels_Object = MibScalar
cifeClearAllTunnels = _CifeClearAllTunnels_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 1, 1),
    _CifeClearAllTunnels_Type()
)
cifeClearAllTunnels.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cifeClearAllTunnels.setStatus("current")
if mibBuilder.loadTexts:
    cifeClearAllTunnels.setDescription("Clears all the tunnels of a specific type. 'none' is returned on reading this object. 'clearIPSec' all the IPSec tunnels are cleared. 'clearFCSP' all FCSP tunnels are cleared. ")
_CifeTunnelExtTable_Object = MibTable
cifeTunnelExtTable = _CifeTunnelExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2)
)
if mibBuilder.loadTexts:
    cifeTunnelExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtTable.setDescription("The Phase-1 Internet Key Exchange Tunnel Table. There is one entry in this table for each active IKE tunnel. This table is an extension to cifIkeTunnelTable defined in CISCO-IKE-FLOW-MIB. Some information in this table is also present in the cisgIpsSgTunnelTable, but the table is indexed differently so that the rows in this table are grouped/ordered by domain of interpretation (DOI). ")
_CifeTunnelExtEntry_Object = MibTableRow
cifeTunnelExtEntry = _CifeTunnelExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2, 1)
)
cifeTunnelExtEntry.setIndexNames(
    (0, "CISCO-IKE-FLOW-EXT-MIB", "cifeTunnelExtDoi"),
    (0, "CISCO-IPSEC-SIGNALING-MIB", "cisgIpsSgProtocol"),
    (0, "CISCO-IPSEC-SIGNALING-MIB", "cisgIpsSgTunIndex"),
)
if mibBuilder.loadTexts:
    cifeTunnelExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtEntry.setDescription("Each entry contains the attributes associated with an active IKE Tunnel, identified by cisgIpsSgTunIndex, for the IKE protocol, identified by cisgIpsSgProtocol, in this DOI, identified by cifeTunnelExtDoi. ")
_CifeTunnelExtDoi_Type = CIKEIsakmpDoi
_CifeTunnelExtDoi_Object = MibTableColumn
cifeTunnelExtDoi = _CifeTunnelExtDoi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2, 1, 1),
    _CifeTunnelExtDoi_Type()
)
cifeTunnelExtDoi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cifeTunnelExtDoi.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtDoi.setDescription("This identifies the DOI of Phase-2 operations in which this control tunnel operates. This may be used to identify the Phase-2 protocol. ")
_CifeTunnelExtLocalIdenType_Type = CIPsecPhase1PeerIdentityType
_CifeTunnelExtLocalIdenType_Object = MibTableColumn
cifeTunnelExtLocalIdenType = _CifeTunnelExtLocalIdenType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2, 1, 2),
    _CifeTunnelExtLocalIdenType_Type()
)
cifeTunnelExtLocalIdenType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifeTunnelExtLocalIdenType.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtLocalIdenType.setDescription("The type of the identity used by the managed entity authenticating itself to the peer in the setup of the IKE tunnel corresponding to this conceptual row. This object would have same value as cisgIpsSgTunLocalType from CISCO-IPSEC-SIGNALLING-MIB. ")


class _CifeTunnelExtLocalIdentity_Type(SnmpAdminString):
    """Custom type cifeTunnelExtLocalIdentity based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CifeTunnelExtLocalIdentity_Type.__name__ = "SnmpAdminString"
_CifeTunnelExtLocalIdentity_Object = MibTableColumn
cifeTunnelExtLocalIdentity = _CifeTunnelExtLocalIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2, 1, 3),
    _CifeTunnelExtLocalIdentity_Type()
)
cifeTunnelExtLocalIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifeTunnelExtLocalIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtLocalIdentity.setDescription("The value of the local peer identity. This object would have same value as cisgIpsSgTunLocalValue from CISCO-IPSEC-SIGNALLING-MIB. ")
_CifeTunnelExtRemoteIdenType_Type = CIPsecPhase1PeerIdentityType
_CifeTunnelExtRemoteIdenType_Object = MibTableColumn
cifeTunnelExtRemoteIdenType = _CifeTunnelExtRemoteIdenType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2, 1, 4),
    _CifeTunnelExtRemoteIdenType_Type()
)
cifeTunnelExtRemoteIdenType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifeTunnelExtRemoteIdenType.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtRemoteIdenType.setDescription("The type of the identity used by the peer in authenticating itself to the local entity in the setup of the IKE tunnel corresponding to this conceptual row. This object would have same value as cisgIpsSgTunRemoteType from CISCO-IPSEC-SIGNALLING-MIB. ")


class _CifeTunnelExtRemoteIdentity_Type(SnmpAdminString):
    """Custom type cifeTunnelExtRemoteIdentity based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CifeTunnelExtRemoteIdentity_Type.__name__ = "SnmpAdminString"
_CifeTunnelExtRemoteIdentity_Object = MibTableColumn
cifeTunnelExtRemoteIdentity = _CifeTunnelExtRemoteIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 1, 2, 1, 5),
    _CifeTunnelExtRemoteIdentity_Type()
)
cifeTunnelExtRemoteIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifeTunnelExtRemoteIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtRemoteIdentity.setDescription("The value of the remote peer identity. This object would have same value as cisgIpsSgTunRemoteValue from CISCO-IPSEC-SIGNALLING-MIB. ")
_CiscoIkeFlowExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoIkeFlowExtMIBConform = _CiscoIkeFlowExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 2)
)
_CifeMIBConformances_ObjectIdentity = ObjectIdentity
cifeMIBConformances = _CifeMIBConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 2, 1)
)
_CifeMIBGroups_ObjectIdentity = ObjectIdentity
cifeMIBGroups = _CifeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 2, 2)
)

# Managed Objects groups

cifeGlobalsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 2, 2, 1)
)
cifeGlobalsGroup.setObjects(
    ("CISCO-IKE-FLOW-EXT-MIB", "cifeClearAllTunnels")
)
if mibBuilder.loadTexts:
    cifeGlobalsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cifeGlobalsGroup.setDescription("A collection of objects providing Global IKE configuration. ")

cifeTunnelExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 2, 2, 2)
)
cifeTunnelExtGroup.setObjects(
      *(("CISCO-IKE-FLOW-EXT-MIB", "cifeTunnelExtLocalIdenType"),
        ("CISCO-IKE-FLOW-EXT-MIB", "cifeTunnelExtLocalIdentity"),
        ("CISCO-IKE-FLOW-EXT-MIB", "cifeTunnelExtRemoteIdenType"),
        ("CISCO-IKE-FLOW-EXT-MIB", "cifeTunnelExtRemoteIdentity"))
)
if mibBuilder.loadTexts:
    cifeTunnelExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cifeTunnelExtGroup.setDescription("The collection of objects providing IKE tunnels info. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cifeMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 428, 2, 1, 1)
)
cifeMIBCompliance.setObjects(
      *(("CISCO-IKE-FLOW-EXT-MIB", "cifeGlobalsGroup"),
        ("CISCO-IKE-FLOW-EXT-MIB", "cifeTunnelExtGroup"))
)
if mibBuilder.loadTexts:
    cifeMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cifeMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco IKE extension MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IKE-FLOW-EXT-MIB",
    **{"ciscoIkeFlowExtMIB": ciscoIkeFlowExtMIB,
       "ciscoIkeFlowExtMIBNotifs": ciscoIkeFlowExtMIBNotifs,
       "ciscoIkeFlowExtMIBObjects": ciscoIkeFlowExtMIBObjects,
       "cifeIkeGlobals": cifeIkeGlobals,
       "cifeClearAllTunnels": cifeClearAllTunnels,
       "cifeTunnelExtTable": cifeTunnelExtTable,
       "cifeTunnelExtEntry": cifeTunnelExtEntry,
       "cifeTunnelExtDoi": cifeTunnelExtDoi,
       "cifeTunnelExtLocalIdenType": cifeTunnelExtLocalIdenType,
       "cifeTunnelExtLocalIdentity": cifeTunnelExtLocalIdentity,
       "cifeTunnelExtRemoteIdenType": cifeTunnelExtRemoteIdenType,
       "cifeTunnelExtRemoteIdentity": cifeTunnelExtRemoteIdentity,
       "ciscoIkeFlowExtMIBConform": ciscoIkeFlowExtMIBConform,
       "cifeMIBConformances": cifeMIBConformances,
       "cifeMIBCompliance": cifeMIBCompliance,
       "cifeMIBGroups": cifeMIBGroups,
       "cifeGlobalsGroup": cifeGlobalsGroup,
       "cifeTunnelExtGroup": cifeTunnelExtGroup}
)
