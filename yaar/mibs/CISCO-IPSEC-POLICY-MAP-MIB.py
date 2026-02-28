# SNMP MIB module (CISCO-IPSEC-POLICY-MAP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPSEC-POLICY-MAP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:37 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoIpSecPolMapMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172)
)
if mibBuilder.loadTexts:
    ciscoIpSecPolMapMIB.setLastUpdated("200008171257Z")
if mibBuilder.loadTexts:
    ciscoIpSecPolMapMIB.setOrganization("Tivoli Systems and Cisco Systems")
if mibBuilder.loadTexts:
    ciscoIpSecPolMapMIB.setContactInfo("Tivoli Systems Research Triangle Park, NC Cisco Systems Enterprise Business Management Unit Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsecurity@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpSecPolMapMIB.setDescription("The MIB module maps the IPSec entities created dynamically to the policy entities that caused them. This is an appendix to the IPSEC-MONITOR-MIB that has been proposed to IETF for monitoring IPSec based Virtual Private Networks. Overview of Cisco IPsec Policy Map MIB MIB description There are two components to this MIB: #1 a table that maps an IPSec Phase-1 tunnel to the Internet Security Association and Key Exchange (ISAKMP) Policy and #2 a table that maps an IPSec Phase-2 tunnel to the corresponding IPSec Policy element - called 'cryptomaps' - in IOS (Internet Operating System) The first mappin (also called Internet Key Exchange or IKE mapping) yields, given the index of the IKE tunnel in the ikeTunnelTable (IPSEC-MONITOR-MIB), the ISAKMP policy definition defined using the CLI on the managed entity. The IPSec mapping yields, given the index of the IPSec tunnel in the ipSecTunnelTable (IPSEC-MONITOR-MIB), the IPSec transform and the cryptomap definition that gave rise to this tunnel. In implementation and usage, this MIB cannot exist independent of the IPSEC-MONITOR-MIB. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpSecPolMapMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpSecPolMapMIBObjects = _CiscoIpSecPolMapMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1)
)
_IpSecPhaseOnePolMap_ObjectIdentity = ObjectIdentity
ipSecPhaseOnePolMap = _IpSecPhaseOnePolMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 1)
)
_IkePolMapTable_Object = MibTable
ikePolMapTable = _IkePolMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ikePolMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ikePolMapTable.setDescription("The IPSec Phase-1 Internet Key Exchange Tunnel to Policy Mapping Table. There is one entry in this table for each active IPSec Phase-1 Tunnel.")
_IkePolMapEntry_Object = MibTableRow
ikePolMapEntry = _IkePolMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 1, 1, 1)
)
ikePolMapEntry.setIndexNames(
    (0, "CISCO-IPSEC-POLICY-MAP-MIB", "ikePolMapTunIndex"),
)
if mibBuilder.loadTexts:
    ikePolMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ikePolMapEntry.setDescription("Each entry contains the attributes associated with mapping an active IPSec Phase-1 IKE Tunnel to it's configured Policy definition.")


class _IkePolMapTunIndex_Type(Integer32):
    """Custom type ikePolMapTunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IkePolMapTunIndex_Type.__name__ = "Integer32"
_IkePolMapTunIndex_Object = MibTableColumn
ikePolMapTunIndex = _IkePolMapTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 1, 1, 1, 1),
    _IkePolMapTunIndex_Type()
)
ikePolMapTunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ikePolMapTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    ikePolMapTunIndex.setDescription("The index of the IPSec Phase-1 Tunnel to Policy Map Table. The value of the index is the number used to represent this IPSec Phase-1 Tunnel in the IPSec MIB (ikeTunIndex in the ikeTunnelTable).")


class _IkePolMapPolicyNum_Type(Integer32):
    """Custom type ikePolMapPolicyNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IkePolMapPolicyNum_Type.__name__ = "Integer32"
_IkePolMapPolicyNum_Object = MibTableColumn
ikePolMapPolicyNum = _IkePolMapPolicyNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 1, 1, 1, 2),
    _IkePolMapPolicyNum_Type()
)
ikePolMapPolicyNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ikePolMapPolicyNum.setStatus("current")
if mibBuilder.loadTexts:
    ikePolMapPolicyNum.setDescription("The number of the locally defined ISAKMP policy used to establish the IPSec IKE Phase-1 Tunnel. This is the number which was used on the crypto command. For example, if the configuration command was: ==> crypto isakmp policy 15 then the value of this object would be 15. If ISAKMP was not used to establish this tunnel, then the value of this object will be zero.")
_IpSecPhaseTwoPolMap_ObjectIdentity = ObjectIdentity
ipSecPhaseTwoPolMap = _IpSecPhaseTwoPolMap_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2)
)
_IpSecPolMapTable_Object = MibTable
ipSecPolMapTable = _IpSecPolMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ipSecPolMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapTable.setDescription("The IPSec Phase-2 Tunnel to Policy Mapping Table. There is one entry in this table for each active IPSec Phase-2 Tunnel.")
_IpSecPolMapEntry_Object = MibTableRow
ipSecPolMapEntry = _IpSecPolMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1, 1)
)
ipSecPolMapEntry.setIndexNames(
    (0, "CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPolMapTunIndex"),
)
if mibBuilder.loadTexts:
    ipSecPolMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapEntry.setDescription("Each entry contains the attributes associated with mapping an active IPSec Phase-2 Tunnel to its configured Policy definition.")


class _IpSecPolMapTunIndex_Type(Integer32):
    """Custom type ipSecPolMapTunIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IpSecPolMapTunIndex_Type.__name__ = "Integer32"
_IpSecPolMapTunIndex_Object = MibTableColumn
ipSecPolMapTunIndex = _IpSecPolMapTunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1, 1, 1),
    _IpSecPolMapTunIndex_Type()
)
ipSecPolMapTunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ipSecPolMapTunIndex.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapTunIndex.setDescription("The index of the IPSec Phase-2 Tunnel to Policy Map Table. The value of the index is the number used to represent this IPSec Phase-2 Tunnel in the IPSec MIB (ipSecTunIndex in the ipSecTunnelTable).")
_IpSecPolMapCryptoMapName_Type = DisplayString
_IpSecPolMapCryptoMapName_Object = MibTableColumn
ipSecPolMapCryptoMapName = _IpSecPolMapCryptoMapName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1, 1, 2),
    _IpSecPolMapCryptoMapName_Type()
)
ipSecPolMapCryptoMapName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipSecPolMapCryptoMapName.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapCryptoMapName.setDescription("The value of this object should be the name of the IPSec Policy (cryptomap) as assigned by the operator while configuring the policy of the IPSec traffic. For instance, on an IOS router, the if the command entered to configure the IPSec policy was ==> crypto map ftpPolicy 10 ipsec-isakmp then the value of this object would be 'ftpPolicy'.")


class _IpSecPolMapCryptoMapNum_Type(Integer32):
    """Custom type ipSecPolMapCryptoMapNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_IpSecPolMapCryptoMapNum_Type.__name__ = "Integer32"
_IpSecPolMapCryptoMapNum_Object = MibTableColumn
ipSecPolMapCryptoMapNum = _IpSecPolMapCryptoMapNum_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1, 1, 3),
    _IpSecPolMapCryptoMapNum_Type()
)
ipSecPolMapCryptoMapNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipSecPolMapCryptoMapNum.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapCryptoMapNum.setDescription("The value of this object should be the priority of the IPSec Policy (cryptomap) assigned by the operator while configuring the policy of this IPSec tunnel. For instance, on an IOS router, the if the command entered to configure the IPSec policy was ==> crypto map ftpPolicy 10 ipsec-isakmp then the value of this object would be 10.")
_IpSecPolMapAclString_Type = DisplayString
_IpSecPolMapAclString_Object = MibTableColumn
ipSecPolMapAclString = _IpSecPolMapAclString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1, 1, 4),
    _IpSecPolMapAclString_Type()
)
ipSecPolMapAclString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipSecPolMapAclString.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapAclString.setDescription("The value of this object is the number or the name of the access control string (ACL) that caused this IPSec tunnel to be established. The ACL that causes an IPSec tunnel to be established is referenced by the cryptomap of the tunnel. The ACL identifies the traffic that requires protection as defined by the policy. For instance, the ACL that requires FTP traffic between local subnet 172.16.14.0 and a remote subnet 172.16.16.0 to be protected is defined as ==>access-list 101 permit tcp 172.16.14.0 0.0.0.255 172.16.16.0 0.0.0.255 eq ftp When this command causes an IPSec tunnel to be established, the object 'ipSecPolMapAclString' assumes the string value '101'. If the ACL is a named list such as ==> ip access-list standard myAcl permit 172.16.16.8 0.0.0.0 then the value of this MIB element corresponding to IPSec tunnel that was created by this ACL would be 'myAcl'.")
_IpSecPolMapAceString_Type = DisplayString
_IpSecPolMapAceString_Object = MibTableColumn
ipSecPolMapAceString = _IpSecPolMapAceString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 1, 2, 1, 1, 5),
    _IpSecPolMapAceString_Type()
)
ipSecPolMapAceString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ipSecPolMapAceString.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPolMapAceString.setDescription("The value of this object is the access control entry (ACE) within the ACL that caused this IPSec tunnel to be established. For instance, if an ACL defines access for two traffic streams (FTP and SNMP) as follows: access-list 101 permit tcp 172.16.14.0 0.0.0.255 172.16.16.0 0.0.0.255 eq ftp access-list 101 permit udp 172.16.14.0 0.0.0.255 host 172.16.16.1 eq 161 When associated with an IPSec policy, the second element of the ACL gives rise to an IPSec tunnel in the wake of SNMP traffic. The value of the object 'ipSecPolMapAceString' for the IPSec tunnel would be then the string 'access-list 101 permit udp 172.16.14.0 0.0.0.255 host 172.16.16.1 eq 161'")
_CiscoIpSecPolMapMIBNotifPrefix_ObjectIdentity = ObjectIdentity
ciscoIpSecPolMapMIBNotifPrefix = _CiscoIpSecPolMapMIBNotifPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 2)
)
_CiscoIpSecPolMapMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIpSecPolMapMIBConformance = _CiscoIpSecPolMapMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 3)
)
_IpSecPolMapMIBGroups_ObjectIdentity = ObjectIdentity
ipSecPolMapMIBGroups = _IpSecPolMapMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 3, 1)
)
_IpSecPolMapMIBCompliances_ObjectIdentity = ObjectIdentity
ipSecPolMapMIBCompliances = _IpSecPolMapMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 3, 2)
)

# Managed Objects groups

ipSecPhaseOnePolMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 3, 1, 1)
)
ipSecPhaseOnePolMapGroup.setObjects(
    ("CISCO-IPSEC-POLICY-MAP-MIB", "ikePolMapPolicyNum")
)
if mibBuilder.loadTexts:
    ipSecPhaseOnePolMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPhaseOnePolMapGroup.setDescription("This group consists of a: 1) IPSec Phase-1 Policy Map Table")

ipSecPhaseTwoPolMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 3, 1, 2)
)
ipSecPhaseTwoPolMapGroup.setObjects(
      *(("CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPolMapCryptoMapName"),
        ("CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPolMapCryptoMapNum"),
        ("CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPolMapAclString"),
        ("CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPolMapAceString"))
)
if mibBuilder.loadTexts:
    ipSecPhaseTwoPolMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ipSecPhaseTwoPolMapGroup.setDescription("This group consists of a: 1) IPSec Phase-2 Policy Map Table")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ipSecPolMapMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 172, 3, 2, 1)
)
ipSecPolMapMIBCompliance.setObjects(
      *(("CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPhaseOnePolMapGroup"),
        ("CISCO-IPSEC-POLICY-MAP-MIB", "ipSecPhaseTwoPolMapGroup"))
)
if mibBuilder.loadTexts:
    ipSecPolMapMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ipSecPolMapMIBCompliance.setDescription("The compliance statement for SNMP entities for IP Security Protocol Tunnels to Policy definition mappings.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPSEC-POLICY-MAP-MIB",
    **{"ciscoIpSecPolMapMIB": ciscoIpSecPolMapMIB,
       "ciscoIpSecPolMapMIBObjects": ciscoIpSecPolMapMIBObjects,
       "ipSecPhaseOnePolMap": ipSecPhaseOnePolMap,
       "ikePolMapTable": ikePolMapTable,
       "ikePolMapEntry": ikePolMapEntry,
       "ikePolMapTunIndex": ikePolMapTunIndex,
       "ikePolMapPolicyNum": ikePolMapPolicyNum,
       "ipSecPhaseTwoPolMap": ipSecPhaseTwoPolMap,
       "ipSecPolMapTable": ipSecPolMapTable,
       "ipSecPolMapEntry": ipSecPolMapEntry,
       "ipSecPolMapTunIndex": ipSecPolMapTunIndex,
       "ipSecPolMapCryptoMapName": ipSecPolMapCryptoMapName,
       "ipSecPolMapCryptoMapNum": ipSecPolMapCryptoMapNum,
       "ipSecPolMapAclString": ipSecPolMapAclString,
       "ipSecPolMapAceString": ipSecPolMapAceString,
       "ciscoIpSecPolMapMIBNotifPrefix": ciscoIpSecPolMapMIBNotifPrefix,
       "ciscoIpSecPolMapMIBConformance": ciscoIpSecPolMapMIBConformance,
       "ipSecPolMapMIBGroups": ipSecPolMapMIBGroups,
       "ipSecPhaseOnePolMapGroup": ipSecPhaseOnePolMapGroup,
       "ipSecPhaseTwoPolMapGroup": ipSecPhaseTwoPolMapGroup,
       "ipSecPolMapMIBCompliances": ipSecPolMapMIBCompliances,
       "ipSecPolMapMIBCompliance": ipSecPolMapMIBCompliance}
)
