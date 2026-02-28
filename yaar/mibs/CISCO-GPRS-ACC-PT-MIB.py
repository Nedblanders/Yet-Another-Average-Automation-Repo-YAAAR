# SNMP MIB module (CISCO-GPRS-ACC-PT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GPRS-ACC-PT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:29:53 2026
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

(CiscoInetAddressMask,
 InterfaceIndexOrZero) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoInetAddressMask",
    "InterfaceIndexOrZero")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoGprsAccPtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183)
)
if mibBuilder.loadTexts:
    ciscoGprsAccPtMIB.setRevisions(
        ("2012-04-04 00:00",
         "2011-09-22 00:00",
         "2011-03-14 00:00",
         "2010-04-29 00:00",
         "2010-04-02 20:00",
         "2008-12-19 00:00",
         "2008-03-03 00:00",
         "2008-02-27 00:00",
         "2006-08-30 00:00",
         "2006-05-18 13:00",
         "2005-11-22 14:00",
         "2005-10-28 17:00",
         "2004-07-26 02:00",
         "2004-02-11 20:00",
         "2002-08-26 18:00",
         "2002-06-13 18:00",
         "2001-12-28 14:30",
         "2000-07-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGprsAccPtMIB.setLastUpdated("201204040000Z")
if mibBuilder.loadTexts:
    ciscoGprsAccPtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGprsAccPtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGprsAccPtMIB.setDescription("This MIB module supports access point configuration for GGSN in a GPRS system. GPRS [1] is a GSM network providing mobile wireless data communication services. GGSN is the Gateway GPRS Support Node in the GPRS architecture. It provides interworking with external packet-switched networks - PDNs or other data networks. GGSN is a software extension of a router. A GGSN provides data access for its mobile subscribers to parts of the data network identified by the list of APNs configured on the node. The following diagram illustrates the network elements in a GPRS network, and the interfaces between them: +=====+ +======+ +======+ +=====+ | BSS |----| SGSN |--Gn--| GGSN |--Gi--| PDN | +=====+ +======+ +======+ +=====+ ^ ^ /|\\ /|\\ | | | Visited access +--------+ | provider network | Access | | | point | \\|/ | table | V +--------+ +=====+ | MS | +=====+ Access points must be configured on the GGSN. The Access Point Name is defined in GSM 03.03 [2] and consists of two parts, the APN Network Identifier and the APN Operator Identifier (more details in the object description in this MIB module). The cgprsAccPtTable contains the list of APNs supported by this GGSN and a set of engineering parameters that define the access point's operation. This MIB is also supported in the Evolved Packet Core(EPC) architecture. The details of this architecture is discussed in CISCO-EPC-GATEWAY-MIB description. Hence, the MIB will be supported by GGSN Gateway, PDN Gateway(PGW), Serving Gateway(SGW) and a combined PGW and SGW Gateway SPGW(SGW PGW Gateway). Acronyms and terms: 3GPP 3rd Generation Partnership Project APN Access Point Name BSS Base Station Subsystem CAC Call Admission Control COA Change of Authorization CSG2 Content Service Gateway Release 2 ETSI European Telecommunications Standards Institute Gi Name of the Interface between GGSN and PDN Gn Name of the Interface between GGSN and SGSN GGSN Gateway GPRS Support Node GPRS General Packet Radio Service GSM Global System for Mobile communication Gx Dynamic Charging and Policy Interface IMS IP Multimedia Subsystem MME Mobility Management Entity MS Mobile Station P-CSCF Proxy Call Session Control Function PCO Protocol Config Options PDF Policy Decision Function PDN Public Data Network PDP Packet Data Protocol PLMN Public Land Mobile Network QOS Quality Of Service SGSN Serving GPRS support Node UE User Equipment VPN Virtual Private Network VRF VPN Routing and Forwarding REFERENCE [1] GSM 03.60: Digital cellular telecommunications system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 2. [2] GSM 03.03: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 1.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AccessControlListId(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2699),
    )

    if mibBuilder.loadTexts:
        description = "Access Control List (ACL) specifies criteria by which packets are evaluated as matching or non-matching. The ACL also specifies an action which is applied to packets which match. Objects which use this textual convention identify ACLs. ACLs are configured/defined outside the scope of this MIB. The value of an object with this syntax associates to an ACL with the same ACL number."


class AccessControlListOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 199),
        ValueRangeConstraint(1300, 2699),
    )

    if mibBuilder.loadTexts:
        description = "Access Control List (ACL) specifies criteria by which packets are evaluated as matching or non-matching. The ACL also specifies an action which is applied to packets which match. Objects which use this textual convention identify ACLs. ACLs are configured/defined outside the scope of this MIB. The value of an object with this syntax associates to an ACL with the same ACL number. A value of zero indicates no ACL is configured."


class AccessControlListName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "Access Control List (ACL) specifies the criteria by which packets are evaluated as matching or non-matching. The ACL also specifies an action, which is applied to packets which match. Objects which use this textual convention identify ACLs. ACLs are configured/defined outside the scope of this MIB. The name of an object with this syntax associates to an ACL with the same ACL name."


# MIB Managed Objects in the order of their OIDs

_CiscoGprsAccPtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGprsAccPtMIBObjects = _CiscoGprsAccPtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1)
)
_CiscoGprsAccPtConfig_ObjectIdentity = ObjectIdentity
ciscoGprsAccPtConfig = _CiscoGprsAccPtConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1)
)
_CgprsAccPtTable_Object = MibTable
cgprsAccPtTable = _CgprsAccPtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTable.setDescription("This table contains a list of access points configured on this Gateway.")
_CgprsAccPtEntry_Object = MibTableRow
cgprsAccPtEntry = _CgprsAccPtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1)
)
cgprsAccPtEntry.setIndexNames(
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIndex"),
)
if mibBuilder.loadTexts:
    cgprsAccPtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtEntry.setDescription("A description of an access point. Access point parameters cannot be changed when active PDP's or Bearer's exists on the Gateway.")


class _CgprsAccPtIndex_Type(Unsigned32):
    """Custom type cgprsAccPtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgprsAccPtIndex_Type.__name__ = "Unsigned32"
_CgprsAccPtIndex_Object = MibTableColumn
cgprsAccPtIndex = _CgprsAccPtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 1),
    _CgprsAccPtIndex_Type()
)
cgprsAccPtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIndex.setDescription("A locally unique identifier for this access point on this Gateway.")
_CgprsAccPtRowStatus_Type = RowStatus
_CgprsAccPtRowStatus_Object = MibTableColumn
cgprsAccPtRowStatus = _CgprsAccPtRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 2),
    _CgprsAccPtRowStatus_Type()
)
cgprsAccPtRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRowStatus.setDescription("This object is used to create or delete conceptual row in this table. To create a row, set this object to 'createAndGo'. There are no mandatory objects in a create request. To delete a row, set this object to 'destroy'.")


class _CgprsAccPtName_Type(SnmpAdminString):
    """Custom type cgprsAccPtName based on SnmpAdminString"""
    defaultHexValue = ""

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )


_CgprsAccPtName_Type.__name__ = "SnmpAdminString"
_CgprsAccPtName_Object = MibTableColumn
cgprsAccPtName = _CgprsAccPtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 3),
    _CgprsAccPtName_Type()
)
cgprsAccPtName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtName.setReference("GSM 03.03: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 1.")
if mibBuilder.loadTexts:
    cgprsAccPtName.setDescription("The Access Point Name. It is composed of two parts: - The APN Network Identifier is mandatory and is a fully qualified domain name according to the DNS naming conventions, e.g., 'company.com.'. - The APN Operator Identifier is optional. It is a fully qualified domain name according to the DNS naming convention, and consists of three labels, the last of which must be '.gprs'. For example, 'mncyyyy.mcczzzz.gprs'. An example of a full APN name with both the Network and operator identifiers is 'company.com.mncyyyy.mcczzzz.gprs'.")


class _CgprsAccPtMode_Type(Integer32):
    """Custom type cgprsAccPtMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("transparent", 1),
          ("nontransparent", 2))
    )


_CgprsAccPtMode_Type.__name__ = "Integer32"
_CgprsAccPtMode_Object = MibTableColumn
cgprsAccPtMode = _CgprsAccPtMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 4),
    _CgprsAccPtMode_Type()
)
cgprsAccPtMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtMode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMode.setDescription("Specifies the type of access allowed to the PDN through this access point. - 'transparent', indicates that users can access without authentication. - 'nontransparent', indicates that users must be authenticated by the Gateway.")


class _CgprsAccPtIpAddressPool_Type(Integer32):
    """Custom type cgprsAccPtIpAddressPool based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("global", 1),
          ("dhcp", 2),
          ("radius", 3),
          ("disable", 4),
          ("local", 5))
    )


_CgprsAccPtIpAddressPool_Type.__name__ = "Integer32"
_CgprsAccPtIpAddressPool_Object = MibTableColumn
cgprsAccPtIpAddressPool = _CgprsAccPtIpAddressPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 5),
    _CgprsAccPtIpAddressPool_Type()
)
cgprsAccPtIpAddressPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddressPool.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddressPool.setDescription("Specifies a dynamic address allocation method for this access point. - 'global', which indicates that no method is defined specifically to this access point and the DHCP or radius server configured for this Gateway 'globally' will be used to allocation a dynamic IP address to the user. - 'dhcp', which indicates that the DHCP server will be used. - 'radius', which indicates that the radius server will be used. - 'disable', which indicates that dynamic address allocation is disabled. - 'local', indicates that local address pool configured on the Gateway is going to be used. cgprsAccPtIpAddrLocalPoolName denotes the name of the corresponding address pool.")
_CgprsAccPtDHCPServerPri_Type = IpAddress
_CgprsAccPtDHCPServerPri_Object = MibTableColumn
cgprsAccPtDHCPServerPri = _CgprsAccPtDHCPServerPri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 6),
    _CgprsAccPtDHCPServerPri_Type()
)
cgprsAccPtDHCPServerPri.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDHCPServerPri.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDHCPServerPri.setDescription("This object specifies the IP address of the primary DHCP server from which a mobile subscriber can request an IP address assignment for the access of this APN. In case this DHCP server is not available, the secondary DHCP server is used.")
_CgprsAccPtDHCPServerSec_Type = IpAddress
_CgprsAccPtDHCPServerSec_Object = MibTableColumn
cgprsAccPtDHCPServerSec = _CgprsAccPtDHCPServerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 7),
    _CgprsAccPtDHCPServerSec_Type()
)
cgprsAccPtDHCPServerSec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDHCPServerSec.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDHCPServerSec.setDescription("The IP address of the secondary DHCP server. The secondary DHCP server is used if the primary DHCP server is not available. This object can be set after configuring primary DHCP server.")
_CgprsAccPtDHCPGwAddr_Type = IpAddress
_CgprsAccPtDHCPGwAddr_Object = MibTableColumn
cgprsAccPtDHCPGwAddr = _CgprsAccPtDHCPGwAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 8),
    _CgprsAccPtDHCPGwAddr_Type()
)
cgprsAccPtDHCPGwAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDHCPGwAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDHCPGwAddr.setDescription("This object specifies the DHCP Gateway address that is used in the 'giaddr' field of the DHCP request. It is used by DHCP to determine from which pool the IP address will be allocated. If no DHCP Gateway is specified, the IP address associated with the Gn interface is used.")
_CgprsAccPtRadiusServerPri_Type = IpAddress
_CgprsAccPtRadiusServerPri_Object = MibTableColumn
cgprsAccPtRadiusServerPri = _CgprsAccPtRadiusServerPri_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 9),
    _CgprsAccPtRadiusServerPri_Type()
)
cgprsAccPtRadiusServerPri.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRadiusServerPri.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtRadiusServerPri.setDescription("This object specifies the IP address of the primary RADIUS server used by this access point to authenticate and/or authorize mobile users to access the PDN. In case this RADIUS server is not available, the secondary will be used. Obsoleted by cgprsAccPtAaaAuthServerGroup and cgprsAccPtAaaAccountServerGroup.")
_CgprsAccPtRadiusServerSec_Type = IpAddress
_CgprsAccPtRadiusServerSec_Object = MibTableColumn
cgprsAccPtRadiusServerSec = _CgprsAccPtRadiusServerSec_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 10),
    _CgprsAccPtRadiusServerSec_Type()
)
cgprsAccPtRadiusServerSec.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRadiusServerSec.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtRadiusServerSec.setDescription("Specifies a secondary RADIUS server. The secondary RADIUS server will be used if the primary RADIUS server is not available. Obsoleted by cgprsAccPtAaaAuthServerGroup and cgprsAccPtAaaAccountServerGroup.")
_CgprsAccPtIPAccListGroupIn_Type = AccessControlListId
_CgprsAccPtIPAccListGroupIn_Object = MibTableColumn
cgprsAccPtIPAccListGroupIn = _CgprsAccPtIPAccListGroupIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 11),
    _CgprsAccPtIPAccListGroupIn_Type()
)
cgprsAccPtIPAccListGroupIn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListGroupIn.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListGroupIn.setDescription("This object specifies the ACL against which to compare packets received at this Access Point from the PDN for forwarding towards an MS. Access list at the access point level is used to control which packets are allowed access between the APN and the MS. Access violations by a packet according to the rules in this ACL could cause this packet to be dropped or its PDP or Bearer session terminated. Which of these treatments is taken is specified by the object cgprsAccPtAccessViolation. This object is ignored if cgprsAccPtIPAccListInEnable is set to 'false'.")
_CgprsAccPtIPAccListGroupOut_Type = AccessControlListId
_CgprsAccPtIPAccListGroupOut_Object = MibTableColumn
cgprsAccPtIPAccListGroupOut = _CgprsAccPtIPAccListGroupOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 12),
    _CgprsAccPtIPAccListGroupOut_Type()
)
cgprsAccPtIPAccListGroupOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListGroupOut.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListGroupOut.setDescription("This object specifies the ACL against which to compare packets originated by an MS and received by at this Access Point for forwarding to the PDN. Access list at the access point level is used to control which packets are allowed access between the APN and the MS. Access violations by a packet according to the rules in this ACL could cause this packet to be dropped or its PDP or Bearer session terminated. Which of these treatments is taken is specified by the object cgprsAccPtAccessViolation. This object is ignored if cgprsAccPtIPAccListOutEnable is set to 'false'.")


class _CgprsAccPtIfIndex_Type(InterfaceIndexOrZero):
    """Custom type cgprsAccPtIfIndex based on InterfaceIndexOrZero"""
    defaultValue = 0


_CgprsAccPtIfIndex_Type.__name__ = "InterfaceIndexOrZero"
_CgprsAccPtIfIndex_Object = MibTableColumn
cgprsAccPtIfIndex = _CgprsAccPtIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 13),
    _CgprsAccPtIfIndex_Type()
)
cgprsAccPtIfIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIfIndex.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtIfIndex.setDescription("Specifies an interface to be used by GGSN on Gi interface. The value zero indicates that no interface is specified. The cgprsAccPtIfNextHop must be specified if this object is set to the Gi associated interface.")
_CgprsAccPtIfNextHop_Type = IpAddress
_CgprsAccPtIfNextHop_Object = MibTableColumn
cgprsAccPtIfNextHop = _CgprsAccPtIfNextHop_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 14),
    _CgprsAccPtIfNextHop_Type()
)
cgprsAccPtIfNextHop.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIfNextHop.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtIfNextHop.setDescription("Specifies the IP address of the next hop for the Gi interface, specified by cgprsAccPtIfIndex. This value is mandatory if the value of cgprsAccPtIfIndex is non-zero. Setting the cgprsAccPtIfIndex object to zero will reset this object to the value of '00000000'H, which means it is not used.")


class _CgprsAccPtAccessViolation_Type(Integer32):
    """Custom type cgprsAccPtAccessViolation based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("discardPacket", 1),
          ("terminateSession", 2))
    )


_CgprsAccPtAccessViolation_Type.__name__ = "Integer32"
_CgprsAccPtAccessViolation_Object = MibTableColumn
cgprsAccPtAccessViolation = _CgprsAccPtAccessViolation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 15),
    _CgprsAccPtAccessViolation_Type()
)
cgprsAccPtAccessViolation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAccessViolation.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAccessViolation.setDescription("Specifies how access violation should be treated. An access violation occurs if the IP packets violates any rules in ACL as specified by either cgprsAccPtIPAccListGroupIn or cgprsAccPtIPAccListGroupOut. - 'discardPacket', packets are discarded. - 'terminateSession', the user's session is terminated.")


class _CgprsAccPtSubrRequired_Type(TruthValue):
    """Custom type cgprsAccPtSubrRequired based on TruthValue"""
    defaultValue = 2


_CgprsAccPtSubrRequired_Type.__name__ = "TruthValue"
_CgprsAccPtSubrRequired_Object = MibTableColumn
cgprsAccPtSubrRequired = _CgprsAccPtSubrRequired_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 16),
    _CgprsAccPtSubrRequired_Type()
)
cgprsAccPtSubrRequired.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtSubrRequired.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSubrRequired.setDescription("This object indicates if a user needs to subscribe to this access point before accessing it.")


class _CgprsAccPtNetworkInitiated_Type(TruthValue):
    """Custom type cgprsAccPtNetworkInitiated based on TruthValue"""
    defaultValue = 2


_CgprsAccPtNetworkInitiated_Type.__name__ = "TruthValue"
_CgprsAccPtNetworkInitiated_Object = MibTableColumn
cgprsAccPtNetworkInitiated = _CgprsAccPtNetworkInitiated_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 17),
    _CgprsAccPtNetworkInitiated_Type()
)
cgprsAccPtNetworkInitiated.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkInitiated.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkInitiated.setDescription("This object indicates whether network (PDN) initiated PDP or Bearer sessions are allowed for this access point. The more common case, is false, which indicates that the PDP or Bearer is initiated by the MS.")
_CgprsAccPtIpAddrAllocations_Type = Gauge32
_CgprsAccPtIpAddrAllocations_Object = MibTableColumn
cgprsAccPtIpAddrAllocations = _CgprsAccPtIpAddrAllocations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 18),
    _CgprsAccPtIpAddrAllocations_Type()
)
cgprsAccPtIpAddrAllocations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddrAllocations.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddrAllocations.setDescription("Indicates the number of IP addresses allocated to MS's. Trigger Condition: This gauge is incremented/decremented by successful completion of create/delete dynamic PDP or Bearer context request message respectively.")
_CgprsAccPtUsers_Type = Gauge32
_CgprsAccPtUsers_Object = MibTableColumn
cgprsAccPtUsers = _CgprsAccPtUsers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 19),
    _CgprsAccPtUsers_Type()
)
cgprsAccPtUsers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtUsers.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtUsers.setDescription("The number of mobile subscribers currently accessing this APN. Obsoleted by cgprsAccPtActivePdps.")


class _CgprsAccPtIdlePdpPurgeTimer_Type(Unsigned32):
    """Custom type cgprsAccPtIdlePdpPurgeTimer based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 168),
    )


_CgprsAccPtIdlePdpPurgeTimer_Type.__name__ = "Unsigned32"
_CgprsAccPtIdlePdpPurgeTimer_Object = MibTableColumn
cgprsAccPtIdlePdpPurgeTimer = _CgprsAccPtIdlePdpPurgeTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 20),
    _CgprsAccPtIdlePdpPurgeTimer_Type()
)
cgprsAccPtIdlePdpPurgeTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIdlePdpPurgeTimer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIdlePdpPurgeTimer.setUnits("hours")
if mibBuilder.loadTexts:
    cgprsAccPtIdlePdpPurgeTimer.setDescription("This object indicates maximum idle connection time allowed to the PDP or Bearer context before termination of the GTP session. A value of 0 means session idle timer is not used.")


class _CgprsAccPtBlockMsRoaming_Type(TruthValue):
    """Custom type cgprsAccPtBlockMsRoaming based on TruthValue"""
    defaultValue = 2


_CgprsAccPtBlockMsRoaming_Type.__name__ = "TruthValue"
_CgprsAccPtBlockMsRoaming_Object = MibTableColumn
cgprsAccPtBlockMsRoaming = _CgprsAccPtBlockMsRoaming_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 21),
    _CgprsAccPtBlockMsRoaming_Type()
)
cgprsAccPtBlockMsRoaming.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtBlockMsRoaming.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtBlockMsRoaming.setDescription("This object indicates whether access to a roaming MS needs to be blocked for this APN.")
_CgprsAccPtAnonymousUserName_Type = SnmpAdminString
_CgprsAccPtAnonymousUserName_Object = MibTableColumn
cgprsAccPtAnonymousUserName = _CgprsAccPtAnonymousUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 22),
    _CgprsAccPtAnonymousUserName_Type()
)
cgprsAccPtAnonymousUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAnonymousUserName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAnonymousUserName.setReference("GSM 03.03: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 1.")
if mibBuilder.loadTexts:
    cgprsAccPtAnonymousUserName.setDescription("This object specifies the anonymous user name, which is used when a MS tries to access a non-transparent APN without supplying user name and password.")
_CgprsAccPtAnonymousUserPassword_Type = SnmpAdminString
_CgprsAccPtAnonymousUserPassword_Object = MibTableColumn
cgprsAccPtAnonymousUserPassword = _CgprsAccPtAnonymousUserPassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 23),
    _CgprsAccPtAnonymousUserPassword_Type()
)
cgprsAccPtAnonymousUserPassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAnonymousUserPassword.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAnonymousUserPassword.setReference("GSM 03.03: Digital cellular telecommunication system (Phase 2+); General Packet Radio Service (GPRS); Service description; Stage 1.")
if mibBuilder.loadTexts:
    cgprsAccPtAnonymousUserPassword.setDescription("This object specifies the password corresponding to cgprsAccPtAnonymousUserName. For security reasons, retrieving this object returns a zero-length string.")


class _CgprsAccPtMsIsdnSuppressed_Type(TruthValue):
    """Custom type cgprsAccPtMsIsdnSuppressed based on TruthValue"""
    defaultValue = 2


_CgprsAccPtMsIsdnSuppressed_Type.__name__ = "TruthValue"
_CgprsAccPtMsIsdnSuppressed_Object = MibTableColumn
cgprsAccPtMsIsdnSuppressed = _CgprsAccPtMsIsdnSuppressed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 24),
    _CgprsAccPtMsIsdnSuppressed_Type()
)
cgprsAccPtMsIsdnSuppressed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtMsIsdnSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsIsdnSuppressed.setReference("GSM 09.02: Digital cellular telecommunication system (Phase 2+); Mobile Application Part (MAP) specification.")
if mibBuilder.loadTexts:
    cgprsAccPtMsIsdnSuppressed.setDescription("This object specifies whether the ISDN ID used by the MS, when authenticating with a radius server, needs to be suppressed or not. When set to 'true', the ISDN ID attribute will not be sent by the Gateway. When set to 'false', the ISDN ID attribute will be sent by the Gateway. To set this object to 'true', AAA radius group for authentication should have been configured on the Gateway(either at global or APN level).")


class _CgprsAccPtMsIsdnSuppressedValue_Type(DisplayString):
    """Custom type cgprsAccPtMsIsdnSuppressedValue based on DisplayString"""
    defaultHexValue = ""

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CgprsAccPtMsIsdnSuppressedValue_Type.__name__ = "DisplayString"
_CgprsAccPtMsIsdnSuppressedValue_Object = MibTableColumn
cgprsAccPtMsIsdnSuppressedValue = _CgprsAccPtMsIsdnSuppressedValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 25),
    _CgprsAccPtMsIsdnSuppressedValue_Type()
)
cgprsAccPtMsIsdnSuppressedValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtMsIsdnSuppressedValue.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsIsdnSuppressedValue.setReference("GSM 09.02: Digital cellular telecommunication system (Phase 2+); Mobile Application Part (MAP) specification.")
if mibBuilder.loadTexts:
    cgprsAccPtMsIsdnSuppressedValue.setDescription("This object specifies the value that will be transmitted to the radius server in place of mobile stations ISDN ID. This object can only be set if cgprsAccPtMsIsdnSuppressed is 'true'. Valid characters for this object are 0..9, a, b, c, * and #. If no value is set, no MS-ISDN ID will be sent to the radius server.")
_CgprsAccPtAaaAuthServerGroup_Type = SnmpAdminString
_CgprsAccPtAaaAuthServerGroup_Object = MibTableColumn
cgprsAccPtAaaAuthServerGroup = _CgprsAccPtAaaAuthServerGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 26),
    _CgprsAccPtAaaAuthServerGroup_Type()
)
cgprsAccPtAaaAuthServerGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAuthServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAuthServerGroup.setDescription("This object specifies the AAA radius server group that is used for authentication by this APN.")
_CgprsAccPtAaaAccountServerGroup_Type = SnmpAdminString
_CgprsAccPtAaaAccountServerGroup_Object = MibTableColumn
cgprsAccPtAaaAccountServerGroup = _CgprsAccPtAaaAccountServerGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 27),
    _CgprsAccPtAaaAccountServerGroup_Type()
)
cgprsAccPtAaaAccountServerGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountServerGroup.setDescription("This object specifies the AAA radius server group that is used for accounting by this APN. If no group is specified for accounting, cgprsAccPtAaaAuthServerGroup will be used.")
_CgprsAccPtAaaAccountingEnable_Type = TruthValue
_CgprsAccPtAaaAccountingEnable_Object = MibTableColumn
cgprsAccPtAaaAccountingEnable = _CgprsAccPtAaaAccountingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 28),
    _CgprsAccPtAaaAccountingEnable_Type()
)
cgprsAccPtAaaAccountingEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountingEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountingEnable.setDescription("This object is used to enable accounting when the APN is in 'transparent' mode. When the object is set to 'true', cgprsAccPtAaaAccountServerGroup is used for accounting. If cgprsAccPtAaaAccountServerGroup is not specified, cgprsAccPtAaaAuthServerGroup will be used. When the APN is in 'non-transparent' mode, the accounting will always be enabled i.e., this object will be 'true' by default.")


class _CgprsAccPtType_Type(Integer32):
    """Custom type cgprsAccPtType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("real", 1),
          ("virtual", 2),
          ("virtualPreAuth", 3))
    )


_CgprsAccPtType_Type.__name__ = "Integer32"
_CgprsAccPtType_Object = MibTableColumn
cgprsAccPtType = _CgprsAccPtType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 29),
    _CgprsAccPtType_Type()
)
cgprsAccPtType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtType.setDescription("This object specifies the type of APN. 'virtual' - Specifies an APN type that is not associated with any specific physical target network on the Gateway. When this object is set to 'virtual', all other APN parameters are ignored. 'real' - Specifies an APN type that corresponds to a physical interface to an external network on the Gateway. 'virtualPreAuth' - Specifies an APN type that is not associated with any specific physical target network on the Gateway. It applies a pre-authentication phase for any create PDP or Bearer request that includes a virtual APN. During pre-authentication, an Access-Request message is sent to an AAA server and the AAA server then returns a target APN encoded in a Radius attribute in the Access-Accept message.")
_CgprsAccPtVrfName_Type = SnmpAdminString
_CgprsAccPtVrfName_Object = MibTableColumn
cgprsAccPtVrfName = _CgprsAccPtVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 30),
    _CgprsAccPtVrfName_Type()
)
cgprsAccPtVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtVrfName.setDescription("This object specifies the name of the VRF with which this APN is associated.")


class _CgprsAccPtDhcpAddrSpace_Type(Integer32):
    """Custom type cgprsAccPtDhcpAddrSpace based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("global", 1),
          ("vrf", 2))
    )


_CgprsAccPtDhcpAddrSpace_Type.__name__ = "Integer32"
_CgprsAccPtDhcpAddrSpace_Object = MibTableColumn
cgprsAccPtDhcpAddrSpace = _CgprsAccPtDhcpAddrSpace_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 31),
    _CgprsAccPtDhcpAddrSpace_Type()
)
cgprsAccPtDhcpAddrSpace.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrSpace.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrSpace.setDescription("This object specifies the address space used by the dhcp server. This object can only be set if cgprsAccPtDHCPServerPri is set.")


class _CgprsAccPtPppRegenEnable_Type(TruthValue):
    """Custom type cgprsAccPtPppRegenEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtPppRegenEnable_Type.__name__ = "TruthValue"
_CgprsAccPtPppRegenEnable_Object = MibTableColumn
cgprsAccPtPppRegenEnable = _CgprsAccPtPppRegenEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 32),
    _CgprsAccPtPppRegenEnable_Type()
)
cgprsAccPtPppRegenEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenEnable.setDescription("This object is used to enable Gateway to regenerate a PPP session for each IP PDP or Bearer context on this APN.")


class _CgprsAccPtPppRegenMaxSessions_Type(Integer32):
    """Custom type cgprsAccPtPppRegenMaxSessions based on Integer32"""
    defaultValue = 65535

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgprsAccPtPppRegenMaxSessions_Type.__name__ = "Integer32"
_CgprsAccPtPppRegenMaxSessions_Object = MibTableColumn
cgprsAccPtPppRegenMaxSessions = _CgprsAccPtPppRegenMaxSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 33),
    _CgprsAccPtPppRegenMaxSessions_Type()
)
cgprsAccPtPppRegenMaxSessions.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenMaxSessions.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenMaxSessions.setDescription("This object specifies the maximum number of regenerated PPP sessions allowed for this access-point. This object can only be set if cgprsAccPtPppRegenEnable is set to 'true'. The maximum value that can be held by this object depends on the Gateway's platform.")


class _CgprsAccPtPppRegenSetupTime_Type(Integer32):
    """Custom type cgprsAccPtPppRegenSetupTime based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgprsAccPtPppRegenSetupTime_Type.__name__ = "Integer32"
_CgprsAccPtPppRegenSetupTime_Object = MibTableColumn
cgprsAccPtPppRegenSetupTime = _CgprsAccPtPppRegenSetupTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 34),
    _CgprsAccPtPppRegenSetupTime_Type()
)
cgprsAccPtPppRegenSetupTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenSetupTime.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenSetupTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenSetupTime.setDescription("This object specifies the maximum tolerance time within which a regenerated PPP session has to fully come up. This object can only be set if cgprsAccPtPppRegenEnable is set to 'true'.")


class _CgprsAccPtAutoAggregation_Type(TruthValue):
    """Custom type cgprsAccPtAutoAggregation based on TruthValue"""
    defaultValue = 2


_CgprsAccPtAutoAggregation_Type.__name__ = "TruthValue"
_CgprsAccPtAutoAggregation_Object = MibTableColumn
cgprsAccPtAutoAggregation = _CgprsAccPtAutoAggregation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 35),
    _CgprsAccPtAutoAggregation_Type()
)
cgprsAccPtAutoAggregation.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAutoAggregation.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAutoAggregation.setDescription("This object is used to enable auto aggregation on this APN. When a user tries to configure entries in cgprsAccPtAggregTable, this object will automatically be set to 'false'. When this object is set to 'true', the entries in cgprsAccPtAggregTable, if any, will be deleted.")


class _CgprsAccPtPcscfServerGroupName_Type(SnmpAdminString):
    """Custom type cgprsAccPtPcscfServerGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )


_CgprsAccPtPcscfServerGroupName_Type.__name__ = "SnmpAdminString"
_CgprsAccPtPcscfServerGroupName_Object = MibTableColumn
cgprsAccPtPcscfServerGroupName = _CgprsAccPtPcscfServerGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 1, 1, 36),
    _CgprsAccPtPcscfServerGroupName_Type()
)
cgprsAccPtPcscfServerGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPcscfServerGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPcscfServerGroupName.setDescription("This object represents the Proxy-CSCF server group that will be used by this APN. The Proxy-CSCF server group contains a list of Proxy-CSCF addresses which will be provided to the MS(UE) in response to a PDP or Bearer contexts for which the P-CSCF address request field is set in PCO.")
_CgprsAccPtAggregTable_Object = MibTable
cgprsAccPtAggregTable = _CgprsAccPtAggregTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cgprsAccPtAggregTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregTable.setDescription("This table contains the list of aggregate routes configured on this APN. Gateway uses a static host route to forward user data packets for each PDP or Bearer context received from Gi interface to Gn interface. Using the aggregate route (address range), total number of static routes implemented in the Gateway for PDP or Bearer requests can be greatly reduced. If there is no aggregate route configured on this access-point, then default aggregate routes configured on Gateway will be used.")
_CgprsAccPtAggregEntry_Object = MibTableRow
cgprsAccPtAggregEntry = _CgprsAccPtAggregEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2, 1)
)
cgprsAccPtAggregEntry.setIndexNames(
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIndex"),
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAggregIpAddrType"),
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAggregIpAddr"),
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAggregIpMask"),
)
if mibBuilder.loadTexts:
    cgprsAccPtAggregEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregEntry.setDescription("An Entry contains the IP network prefix which is used to combine the routes of PDP or Bearer requests for the same network as a single route on the Gateway.")
_CgprsAccPtAggregIpAddrType_Type = InetAddressType
_CgprsAccPtAggregIpAddrType_Object = MibTableColumn
cgprsAccPtAggregIpAddrType = _CgprsAccPtAggregIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2, 1, 1),
    _CgprsAccPtAggregIpAddrType_Type()
)
cgprsAccPtAggregIpAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtAggregIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregIpAddrType.setDescription("This object specifies the type of Internet address denoted by cgprsAccPtAggregIpAddr.")
_CgprsAccPtAggregIpAddr_Type = InetAddress
_CgprsAccPtAggregIpAddr_Object = MibTableColumn
cgprsAccPtAggregIpAddr = _CgprsAccPtAggregIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2, 1, 2),
    _CgprsAccPtAggregIpAddr_Type()
)
cgprsAccPtAggregIpAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtAggregIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregIpAddr.setDescription("This object specifies the IP address whose network prefix is going to be defined by cgprsAccPtAggregIpMask. When this object is set, cgprsAccPtAggregIpMask must be specified.")
_CgprsAccPtAggregIpMask_Type = CiscoInetAddressMask
_CgprsAccPtAggregIpMask_Object = MibTableColumn
cgprsAccPtAggregIpMask = _CgprsAccPtAggregIpMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2, 1, 3),
    _CgprsAccPtAggregIpMask_Type()
)
cgprsAccPtAggregIpMask.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtAggregIpMask.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregIpMask.setDescription("This object specifies the net-mask pertaining to cgprsAccPtAggregIpAddr.")
_CgprsAccPtAggregRowStatus_Type = RowStatus
_CgprsAccPtAggregRowStatus_Object = MibTableColumn
cgprsAccPtAggregRowStatus = _CgprsAccPtAggregRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2, 1, 4),
    _CgprsAccPtAggregRowStatus_Type()
)
cgprsAccPtAggregRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAggregRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")
_CgprsAccPtAggregCsgGroup_Type = SnmpAdminString
_CgprsAccPtAggregCsgGroup_Object = MibTableColumn
cgprsAccPtAggregCsgGroup = _CgprsAccPtAggregCsgGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 2, 1, 5),
    _CgprsAccPtAggregCsgGroup_Type()
)
cgprsAccPtAggregCsgGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAggregCsgGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAggregCsgGroup.setDescription("This object specifies the name of the CSG Group. The value must be same as an entry in cgprsAccPtCsgGroupTable identified by cgprsAccPtCsgGroupName.")
_CgprsAccPtExtTable_Object = MibTable
cgprsAccPtExtTable = _CgprsAccPtExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cgprsAccPtExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtExtTable.setDescription("This table is an extension of cgprsAccPtTable.")
_CgprsAccPtExtEntry_Object = MibTableRow
cgprsAccPtExtEntry = _CgprsAccPtExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtExtEntry.setDescription("An entry in cgprsAccPtExtTable.")


class _CgprsAccPtIPAccListInEnable_Type(TruthValue):
    """Custom type cgprsAccPtIPAccListInEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtIPAccListInEnable_Type.__name__ = "TruthValue"
_CgprsAccPtIPAccListInEnable_Object = MibTableColumn
cgprsAccPtIPAccListInEnable = _CgprsAccPtIPAccListInEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 1),
    _CgprsAccPtIPAccListInEnable_Type()
)
cgprsAccPtIPAccListInEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListInEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListInEnable.setDescription("When this object is set to 'true', ACL denoted by cgprsAccPtIPAccListGroupIn will be active. When set to 'false', it will become inactive.")


class _CgprsAccPtIPAccListOutEnable_Type(TruthValue):
    """Custom type cgprsAccPtIPAccListOutEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtIPAccListOutEnable_Type.__name__ = "TruthValue"
_CgprsAccPtIPAccListOutEnable_Object = MibTableColumn
cgprsAccPtIPAccListOutEnable = _CgprsAccPtIPAccListOutEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 2),
    _CgprsAccPtIPAccListOutEnable_Type()
)
cgprsAccPtIPAccListOutEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListOutEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIPAccListOutEnable.setDescription("When this object is set to 'true', ACL denoted by cgprsAccPtIPAccListGroupOut will be active. When set to 'false', it will become inactive.")


class _CgprsAccPtGtpRespMesgWaitAcctng_Type(TruthValue):
    """Custom type cgprsAccPtGtpRespMesgWaitAcctng based on TruthValue"""
    defaultValue = 2


_CgprsAccPtGtpRespMesgWaitAcctng_Type.__name__ = "TruthValue"
_CgprsAccPtGtpRespMesgWaitAcctng_Object = MibTableColumn
cgprsAccPtGtpRespMesgWaitAcctng = _CgprsAccPtGtpRespMesgWaitAcctng_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 3),
    _CgprsAccPtGtpRespMesgWaitAcctng_Type()
)
cgprsAccPtGtpRespMesgWaitAcctng.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtGtpRespMesgWaitAcctng.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGtpRespMesgWaitAcctng.setDescription("When this object is set to 'true', Gateway waits for a RADIUS accounting response before sending a create PDP or Bearer context response to the MME or SGSN, for create PDP or Bearer context requests received at a particular APN. When this object is set to 'false', Gateway sends create PDP or Bearer response to MME or SGSN after sending a RADIUS start accounting message to the RADIUS server (without waiting for a response from the RADIUS accounting server).")


class _CgprsAccPtImsiSuppressed_Type(TruthValue):
    """Custom type cgprsAccPtImsiSuppressed based on TruthValue"""
    defaultValue = 2


_CgprsAccPtImsiSuppressed_Type.__name__ = "TruthValue"
_CgprsAccPtImsiSuppressed_Object = MibTableColumn
cgprsAccPtImsiSuppressed = _CgprsAccPtImsiSuppressed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 4),
    _CgprsAccPtImsiSuppressed_Type()
)
cgprsAccPtImsiSuppressed.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtImsiSuppressed.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtImsiSuppressed.setReference("3GPP TS 29.061 Release 1999: Digital cellular telecommunications system (Phase 2+) (GSM); Universal Mobile Telecommunications System (UMTS);Interworking between the Public Land Mobile Network (PLMN) supporting Packet Based services and Packet Data Networks (PDN).")
if mibBuilder.loadTexts:
    cgprsAccPtImsiSuppressed.setDescription("This object specifies whether GGSN will be sending the radius attribute, IMSI value, in any of the radius requests to the radius server or not. When set to 'true', the IMSI attribute will not be sent by the GGSN. When set to 'false', the IMSI attribute will be sent by the GGSN. This object is obsoleted by cgprsAccPtSuppressRadiusAttribs.")


class _CgprsAccPtVerifyUpStrTpduSrcAddr_Type(TruthValue):
    """Custom type cgprsAccPtVerifyUpStrTpduSrcAddr based on TruthValue"""
    defaultValue = 2


_CgprsAccPtVerifyUpStrTpduSrcAddr_Type.__name__ = "TruthValue"
_CgprsAccPtVerifyUpStrTpduSrcAddr_Object = MibTableColumn
cgprsAccPtVerifyUpStrTpduSrcAddr = _CgprsAccPtVerifyUpStrTpduSrcAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 5),
    _CgprsAccPtVerifyUpStrTpduSrcAddr_Type()
)
cgprsAccPtVerifyUpStrTpduSrcAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtVerifyUpStrTpduSrcAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtVerifyUpStrTpduSrcAddr.setDescription("When this object is set to 'true', the Gateway will check the upstream TPDU source address against the address previously assigned to this user. If the addresses are different, the TPDU is dropped, the notification cgprsAccPtSecSrcViolNotif is generated and cgprsAccPtSourceAddrViolTpdus is incremented. This check will enable the Gateway to restrict the users with fake identity. When the object is set to 'false', no checking is performed by the Gateway.")


class _CgprsAccPtVerifyUpStrTpduDstAddr_Type(TruthValue):
    """Custom type cgprsAccPtVerifyUpStrTpduDstAddr based on TruthValue"""
    defaultValue = 2


_CgprsAccPtVerifyUpStrTpduDstAddr_Type.__name__ = "TruthValue"
_CgprsAccPtVerifyUpStrTpduDstAddr_Object = MibTableColumn
cgprsAccPtVerifyUpStrTpduDstAddr = _CgprsAccPtVerifyUpStrTpduDstAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 6),
    _CgprsAccPtVerifyUpStrTpduDstAddr_Type()
)
cgprsAccPtVerifyUpStrTpduDstAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtVerifyUpStrTpduDstAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtVerifyUpStrTpduDstAddr.setDescription("When this object is set to 'true', Gateway will check the upstream TPDU destination address against the range of IP addresses reserved for PLMN devices. If there is a match, the TPDU is dropped, the notification cgprsAccPtSecDestViolNotif is generated and cgprsAccPtDestAddrViolTpdus is incremented. The configuration of IP address ranges reserved for PLMN device is out of the scope of this MIB. This check would enable the Gateway to protect the GPRS network from some hacker who may try to flood the Gateway and PLMN nodes with intense data traffic. When the object is set to 'false', no checking is performed by the Gateway.")
_CgprsAccPtRedirInterMobilAddrTyp_Type = InetAddressType
_CgprsAccPtRedirInterMobilAddrTyp_Object = MibTableColumn
cgprsAccPtRedirInterMobilAddrTyp = _CgprsAccPtRedirInterMobilAddrTyp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 7),
    _CgprsAccPtRedirInterMobilAddrTyp_Type()
)
cgprsAccPtRedirInterMobilAddrTyp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilAddrTyp.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilAddrTyp.setDescription("This object indicates the type of Internet address by which cgprsAccPtRedirInterMobilAddr is reachable.")
_CgprsAccPtRedirInterMobilAddr_Type = InetAddress
_CgprsAccPtRedirInterMobilAddr_Object = MibTableColumn
cgprsAccPtRedirInterMobilAddr = _CgprsAccPtRedirInterMobilAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 8),
    _CgprsAccPtRedirInterMobilAddr_Type()
)
cgprsAccPtRedirInterMobilAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilAddr.setDescription("This object represents the IP address of the device to which inter-mobile traffic will be re-directed. When this redirection is active on an APN, before downstream packets exit the Gateway, they are screened to see if they come from other GTP tunnels. If so, they won't be GTP-tunneled downstream, but will get redirected to the device specified by this object and cgprsAccPtRedirInterMobilTraffic is incremented. When this object is set to zero value, inter-mobile traffic will not be redirected i.e., the traffic will get switched through Gateway without going through any Gi interface.")


class _CgprsAccPtSuppressRadiusAttribs_Type(Bits):
    """Custom type cgprsAccPtSuppressRadiusAttribs based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("none", 0),
          ("imsi", 1),
          ("sgsnAddr", 2),
          ("qos", 3))
    )

_CgprsAccPtSuppressRadiusAttribs_Type.__name__ = "Bits"
_CgprsAccPtSuppressRadiusAttribs_Object = MibTableColumn
cgprsAccPtSuppressRadiusAttribs = _CgprsAccPtSuppressRadiusAttribs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 9),
    _CgprsAccPtSuppressRadiusAttribs_Type()
)
cgprsAccPtSuppressRadiusAttribs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtSuppressRadiusAttribs.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuppressRadiusAttribs.setReference("3GPP TS 29.061 Release 1999: Digital cellular telecommunications system (Phase 2+) (GSM); Universal Mobile Telecommunications System (UMTS);Interworking between the Public Land Mobile Network (PLMN) supporting Packet Based services and Packet Data Networks (PDN).")
if mibBuilder.loadTexts:
    cgprsAccPtSuppressRadiusAttribs.setDescription("This object indicates the attributes that will be suppressed by the Gateway in its its authorization and accounting requests to the RADIUS server.")


class _CgprsAccPtInterimAccountinEnable_Type(TruthValue):
    """Custom type cgprsAccPtInterimAccountinEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtInterimAccountinEnable_Type.__name__ = "TruthValue"
_CgprsAccPtInterimAccountinEnable_Object = MibTableColumn
cgprsAccPtInterimAccountinEnable = _CgprsAccPtInterimAccountinEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 10),
    _CgprsAccPtInterimAccountinEnable_Type()
)
cgprsAccPtInterimAccountinEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtInterimAccountinEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtInterimAccountinEnable.setDescription("This object is used to enable Interim Accounting for a PDP or Bearer context on this APN. When set to 'true', accounting updates will be triggered whenever a update PDP or Bearer request is received. This object can set to 'true' only when accounting(cgprsAccPtAaaAccountingEnable) is enabled.")


class _CgprsAccPtSetRadiusAttributes_Type(Bits):
    """Custom type cgprsAccPtSetRadiusAttributes based on Bits"""
    namedValues = NamedValues(
        *(("none", 0),
          ("userNameMsisdn", 1),
          ("accSessIdChargingId", 2))
    )

_CgprsAccPtSetRadiusAttributes_Type.__name__ = "Bits"
_CgprsAccPtSetRadiusAttributes_Object = MibTableColumn
cgprsAccPtSetRadiusAttributes = _CgprsAccPtSetRadiusAttributes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 11),
    _CgprsAccPtSetRadiusAttributes_Type()
)
cgprsAccPtSetRadiusAttributes.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtSetRadiusAttributes.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSetRadiusAttributes.setDescription("This object indicates the values set in various radius attributes by the Gateway while communicating with RADIUS Server. When set to 'none' - reset the value set by the options below. 'userNameMsisdn' - MSISDN of the mobile is sent in the user-name attribute. 'accSessIdChargingId' - Charging ID is sent in the accounting session ID attribute.")


class _CgprsAccPtOperationMode_Type(Integer32):
    """Custom type cgprsAccPtOperationMode based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("inService", 0),
          ("maintenance", 1))
    )


_CgprsAccPtOperationMode_Type.__name__ = "Integer32"
_CgprsAccPtOperationMode_Object = MibTableColumn
cgprsAccPtOperationMode = _CgprsAccPtOperationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 12),
    _CgprsAccPtOperationMode_Type()
)
cgprsAccPtOperationMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtOperationMode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtOperationMode.setDescription("This object denotes the operation mode of this APN. Each mode has different PDP or Bearer context activation and deactivation behavior and is given as below: inService - normal operational mode in which all functions are allowed. cgprsAccPtInServiceNotif notification will be sent to indicate the state change. maintenance - No new PDPs or Bearers can be activated in this state. cgprsAccPtMaintenanceNotif notification will be sent to indicate the state change.")


class _CgprsAccPtAbsoluteSessionTimer_Type(Unsigned32):
    """Custom type cgprsAccPtAbsoluteSessionTimer based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 4294967),
    )


_CgprsAccPtAbsoluteSessionTimer_Type.__name__ = "Unsigned32"
_CgprsAccPtAbsoluteSessionTimer_Object = MibTableColumn
cgprsAccPtAbsoluteSessionTimer = _CgprsAccPtAbsoluteSessionTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 13),
    _CgprsAccPtAbsoluteSessionTimer_Type()
)
cgprsAccPtAbsoluteSessionTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAbsoluteSessionTimer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAbsoluteSessionTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsAccPtAbsoluteSessionTimer.setDescription("Absolute session timer is a RADIUS attribute (#27) sent by the AAA server in the Access-Accept packet. The Gateway will deactivate the PDP or Bearer when this timer expires. This object denotes the timer used by the Gateway when the same is not received from the AAA server. Value of '0' denotes that the timer is disabled.")
_CgprsAccPtRadiusAttrNasId_Type = SnmpAdminString
_CgprsAccPtRadiusAttrNasId_Object = MibTableColumn
cgprsAccPtRadiusAttrNasId = _CgprsAccPtRadiusAttrNasId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 14),
    _CgprsAccPtRadiusAttrNasId_Type()
)
cgprsAccPtRadiusAttrNasId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRadiusAttrNasId.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRadiusAttrNasId.setDescription("This object denotes the value used as NAS ID in the RADIUS access requests sent by the Gateway on this APN. A zero length string needs to be set to unconfigure the NAS ID value.")


class _CgprsAccPtPdpInServicePolicyName_Type(SnmpAdminString):
    """Custom type cgprsAccPtPdpInServicePolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CgprsAccPtPdpInServicePolicyName_Type.__name__ = "SnmpAdminString"
_CgprsAccPtPdpInServicePolicyName_Object = MibTableColumn
cgprsAccPtPdpInServicePolicyName = _CgprsAccPtPdpInServicePolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 15),
    _CgprsAccPtPdpInServicePolicyName_Type()
)
cgprsAccPtPdpInServicePolicyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPdpInServicePolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPdpInServicePolicyName.setDescription("Per PDP or Bearer Policy feature on the Gateway ensures that the PDP or Bearer contexts does not exceed bandwidth negotiated as part of PDP or Bearer context activation procedure. A service policy contains classification and policing parameters, details of the same is out of the scope of this MIB. This object denotes the name of the service policy that is applicable to inbound traffic on all the PDP's pertaining to this APN.")


class _CgprsAccPtPdpOutServicePolicyNam_Type(SnmpAdminString):
    """Custom type cgprsAccPtPdpOutServicePolicyNam based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CgprsAccPtPdpOutServicePolicyNam_Type.__name__ = "SnmpAdminString"
_CgprsAccPtPdpOutServicePolicyNam_Object = MibTableColumn
cgprsAccPtPdpOutServicePolicyNam = _CgprsAccPtPdpOutServicePolicyNam_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 16),
    _CgprsAccPtPdpOutServicePolicyNam_Type()
)
cgprsAccPtPdpOutServicePolicyNam.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPdpOutServicePolicyNam.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPdpOutServicePolicyNam.setDescription("This object denotes the name of the service policy that is applicable to outbound traffic on all the PDP's or Bearer's pertaining to this APN.")


class _CgprsAccPtPppRegenVerifyDomain_Type(TruthValue):
    """Custom type cgprsAccPtPppRegenVerifyDomain based on TruthValue"""
    defaultValue = 2


_CgprsAccPtPppRegenVerifyDomain_Type.__name__ = "TruthValue"
_CgprsAccPtPppRegenVerifyDomain_Object = MibTableColumn
cgprsAccPtPppRegenVerifyDomain = _CgprsAccPtPppRegenVerifyDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 17),
    _CgprsAccPtPppRegenVerifyDomain_Type()
)
cgprsAccPtPppRegenVerifyDomain.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenVerifyDomain.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPppRegenVerifyDomain.setDescription("When this object is set to 'true', a PPP regen session creation would be rejected if the domain name in PCO field is different than the APN name. This object can only be set when cgprsAccPtPppRegenEnable is 'true'.")
_CgprsAccPtIpAddrLocalPoolName_Type = SnmpAdminString
_CgprsAccPtIpAddrLocalPoolName_Object = MibTableColumn
cgprsAccPtIpAddrLocalPoolName = _CgprsAccPtIpAddrLocalPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 18),
    _CgprsAccPtIpAddrLocalPoolName_Type()
)
cgprsAccPtIpAddrLocalPoolName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddrLocalPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddrLocalPoolName.setDescription("This object represents the name of the local address pool used when cgprsAccPtIpAddressPool is set to 'local'.")


class _CgprsAccPtServiceAware_Type(TruthValue):
    """Custom type cgprsAccPtServiceAware based on TruthValue"""
    defaultValue = 2


_CgprsAccPtServiceAware_Type.__name__ = "TruthValue"
_CgprsAccPtServiceAware_Object = MibTableColumn
cgprsAccPtServiceAware = _CgprsAccPtServiceAware_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 19),
    _CgprsAccPtServiceAware_Type()
)
cgprsAccPtServiceAware.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtServiceAware.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtServiceAware.setDescription("This object is to enable service-aware billing (Diameter Credit Control Application [DCCA] support) on the access-point. This object can be set only when the object cGgsnSAServiceAware present in CISCO-GGSN-SERVICE-AWARE-MIB is set to 'true'.")
_CgprsAccPtAdvDownlinkNextHopAddrType_Type = InetAddressType
_CgprsAccPtAdvDownlinkNextHopAddrType_Object = MibTableColumn
cgprsAccPtAdvDownlinkNextHopAddrType = _CgprsAccPtAdvDownlinkNextHopAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 20),
    _CgprsAccPtAdvDownlinkNextHopAddrType_Type()
)
cgprsAccPtAdvDownlinkNextHopAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAdvDownlinkNextHopAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAdvDownlinkNextHopAddrType.setDescription("This object indicates the type of Internet address of downlink next hop address.")
_CgprsAccPtAdvDownlinkNextHopAddr_Type = InetAddress
_CgprsAccPtAdvDownlinkNextHopAddr_Object = MibTableColumn
cgprsAccPtAdvDownlinkNextHopAddr = _CgprsAccPtAdvDownlinkNextHopAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 21),
    _CgprsAccPtAdvDownlinkNextHopAddr_Type()
)
cgprsAccPtAdvDownlinkNextHopAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAdvDownlinkNextHopAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAdvDownlinkNextHopAddr.setDescription("This object advertises the next hop address on the Gateway to which downlink traffic destined for the Gateway is to be routed. The address type is given by the cgprsAccPtAdvDownlinkNextHopAddrType object.")


class _CgprsAccPtGtpUpdateFailDelete_Type(TruthValue):
    """Custom type cgprsAccPtGtpUpdateFailDelete based on TruthValue"""
    defaultValue = 2


_CgprsAccPtGtpUpdateFailDelete_Type.__name__ = "TruthValue"
_CgprsAccPtGtpUpdateFailDelete_Object = MibTableColumn
cgprsAccPtGtpUpdateFailDelete = _CgprsAccPtGtpUpdateFailDelete_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 22),
    _CgprsAccPtGtpUpdateFailDelete_Type()
)
cgprsAccPtGtpUpdateFailDelete.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtGtpUpdateFailDelete.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGtpUpdateFailDelete.setDescription("This object denotes the action to be taken when a COA initiated update request for QOS change fails for a PDP or Bearer context on this Access Point. If the object is set to 'true' and the update response from MME or SGSN (for a update request) is not got after the configured retries or the received response indicates a cause value other than 'request accepted', then the PDP or Bearer context will be deleted by the Gateway.")


class _CgprsAccPtAaaAccountInterPeriod_Type(Unsigned32):
    """Custom type cgprsAccPtAaaAccountInterPeriod based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(15, 71582),
    )


_CgprsAccPtAaaAccountInterPeriod_Type.__name__ = "Unsigned32"
_CgprsAccPtAaaAccountInterPeriod_Object = MibTableColumn
cgprsAccPtAaaAccountInterPeriod = _CgprsAccPtAaaAccountInterPeriod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 23),
    _CgprsAccPtAaaAccountInterPeriod_Type()
)
cgprsAccPtAaaAccountInterPeriod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountInterPeriod.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountInterPeriod.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountInterPeriod.setDescription("This object specifies the periodic accounting timer interval value for the access point. When this object is set to a value, 'interim' type accounting records will be sent at the specified interval for the PDP or Bearer contexts on this APN. When set to '0' the 'interim' type accounting records will not be sent out.")


class _CgprsAccPtAaaAccountInterRadius_Type(TruthValue):
    """Custom type cgprsAccPtAaaAccountInterRadius based on TruthValue"""
    defaultValue = 2


_CgprsAccPtAaaAccountInterRadius_Type.__name__ = "TruthValue"
_CgprsAccPtAaaAccountInterRadius_Object = MibTableColumn
cgprsAccPtAaaAccountInterRadius = _CgprsAccPtAaaAccountInterRadius_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 24),
    _CgprsAccPtAaaAccountInterRadius_Type()
)
cgprsAccPtAaaAccountInterRadius.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountInterRadius.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtAaaAccountInterRadius.setDescription("This object when set to 'true', enables Gateway to receive and use the Accounting Periodic Interval from Radius for the PDP or Bearer contexts on this APN.")


class _CgprsAccPtGxEnable_Type(TruthValue):
    """Custom type cgprsAccPtGxEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtGxEnable_Type.__name__ = "TruthValue"
_CgprsAccPtGxEnable_Object = MibTableColumn
cgprsAccPtGxEnable = _CgprsAccPtGxEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 25),
    _CgprsAccPtGxEnable_Type()
)
cgprsAccPtGxEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtGxEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGxEnable.setDescription("This object when set to 'true', indicates that this APN is Gx enabled.")


class _CgprsAccPtPcscfLoadBalance_Type(TruthValue):
    """Custom type cgprsAccPtPcscfLoadBalance based on TruthValue"""
    defaultValue = 2


_CgprsAccPtPcscfLoadBalance_Type.__name__ = "TruthValue"
_CgprsAccPtPcscfLoadBalance_Object = MibTableColumn
cgprsAccPtPcscfLoadBalance = _CgprsAccPtPcscfLoadBalance_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 26),
    _CgprsAccPtPcscfLoadBalance_Type()
)
cgprsAccPtPcscfLoadBalance.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPcscfLoadBalance.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPcscfLoadBalance.setDescription("The Proxy-CSCF server group represented by the object cgprsAccPtPcscfServerGroupName contains a list of Proxy-CSCF addresses which will be provided to the MS(UE) in the PCO (Protocol Configuration Option) response message. The object cgprsAccPtPcscfLoadBalance when set to 'true', enables Gateway to include the IP address of the least loaded P-CSCF server in the PCO response message. Round Robin algorithm is used for the selection of the least loaded P-CSCF server.")


class _CgprsAccPtNetworkBehindMsEnable_Type(TruthValue):
    """Custom type cgprsAccPtNetworkBehindMsEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtNetworkBehindMsEnable_Type.__name__ = "TruthValue"
_CgprsAccPtNetworkBehindMsEnable_Object = MibTableColumn
cgprsAccPtNetworkBehindMsEnable = _CgprsAccPtNetworkBehindMsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 27),
    _CgprsAccPtNetworkBehindMsEnable_Type()
)
cgprsAccPtNetworkBehindMsEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkBehindMsEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkBehindMsEnable.setDescription("This object when set to 'true', enables the Gateway to support a network behind the Mobile Station.")


class _CgprsAccPtMaxSubnetsBehindMobile_Type(Unsigned32):
    """Custom type cgprsAccPtMaxSubnetsBehindMobile based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16),
    )


_CgprsAccPtMaxSubnetsBehindMobile_Type.__name__ = "Unsigned32"
_CgprsAccPtMaxSubnetsBehindMobile_Object = MibTableColumn
cgprsAccPtMaxSubnetsBehindMobile = _CgprsAccPtMaxSubnetsBehindMobile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 28),
    _CgprsAccPtMaxSubnetsBehindMobile_Type()
)
cgprsAccPtMaxSubnetsBehindMobile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtMaxSubnetsBehindMobile.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMaxSubnetsBehindMobile.setDescription("This object indicates the number of subnetworks that can be permitted behind the Mobile station. This object can be set only when the object cgprsAccPtNetworkBehindMsEnable is set to 'true' as this object can take effect only when cgprsAccPtNetworkBehindMsEnable is 'true'. Setting the value of '0' to this object will not take effect. The value of this object will be set to '0' only if the object cgprsAccPtNetworkBehindMsEnable is set to 'false'.")


class _CgprsAccPtChargingRecordType_Type(Integer32):
    """Custom type cgprsAccPtChargingRecordType based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noconfig", 0),
          ("none", 1),
          ("gcdr", 2),
          ("egcdr", 3))
    )


_CgprsAccPtChargingRecordType_Type.__name__ = "Integer32"
_CgprsAccPtChargingRecordType_Object = MibTableColumn
cgprsAccPtChargingRecordType = _CgprsAccPtChargingRecordType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 29),
    _CgprsAccPtChargingRecordType_Type()
)
cgprsAccPtChargingRecordType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtChargingRecordType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChargingRecordType.setDescription("This object denotes the charging record type of this APN. Each type has different PDP or Bearer context behavior and is given as below: noconfig - When no record type is configured. none - when there are no active PDP or Bearer contexts under this APN gcdr - When the derived record type is gcdr, the Gateway indicates CSG2 that gcdr generation is configured for this user, so that CSG2 will generate service level CDRs. egcdr - When the derived record type is egcdr, the Gateway indicates CSG2 that egcdr generation is configured for this user, so that CSG2 will not generate service level CDRs.")


class _CgprsAccPtChargingGrp_Type(Unsigned32):
    """Custom type cgprsAccPtChargingGrp based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 29),
    )


_CgprsAccPtChargingGrp_Type.__name__ = "Unsigned32"
_CgprsAccPtChargingGrp_Object = MibTableColumn
cgprsAccPtChargingGrp = _CgprsAccPtChargingGrp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 30),
    _CgprsAccPtChargingGrp_Type()
)
cgprsAccPtChargingGrp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtChargingGrp.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChargingGrp.setReference("csgprsCgGroupIndex is defined in CISCO-GPRS-CHARGING-MIB.")
if mibBuilder.loadTexts:
    cgprsAccPtChargingGrp.setDescription("This object provides the charging group identifier to which an access point is associated with. By default the value of this object is 0, it indicates that the default charging group is associated with this access point entry. The value of this object must be same as one of the values identified by cgprsCgGroupIndex.")


class _CgprsAccPtIpAddrPoolNoRedistribute_Type(TruthValue):
    """Custom type cgprsAccPtIpAddrPoolNoRedistribute based on TruthValue"""
    defaultValue = 2


_CgprsAccPtIpAddrPoolNoRedistribute_Type.__name__ = "TruthValue"
_CgprsAccPtIpAddrPoolNoRedistribute_Object = MibTableColumn
cgprsAccPtIpAddrPoolNoRedistribute = _CgprsAccPtIpAddrPoolNoRedistribute_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 31),
    _CgprsAccPtIpAddrPoolNoRedistribute_Type()
)
cgprsAccPtIpAddrPoolNoRedistribute.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddrPoolNoRedistribute.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpAddrPoolNoRedistribute.setDescription("This object indicates whether route propagation from PCOP to SUP (Supervisor) shall occur. This object can be set/unset only when the object cgprsAccPtIpAddressPool is configured. By default the value of this object is false. Setting it to true does not allow the redistribution of routes from PCOP to the SUP.")


class _CgprsAccPtDualAddrEnabled_Type(TruthValue):
    """Custom type cgprsAccPtDualAddrEnabled based on TruthValue"""
    defaultValue = 2


_CgprsAccPtDualAddrEnabled_Type.__name__ = "TruthValue"
_CgprsAccPtDualAddrEnabled_Object = MibTableColumn
cgprsAccPtDualAddrEnabled = _CgprsAccPtDualAddrEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 32),
    _CgprsAccPtDualAddrEnabled_Type()
)
cgprsAccPtDualAddrEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDualAddrEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDualAddrEnabled.setDescription("This object when set to 'true' indicates that the APN has dual stack capability.")


class _CgprsAccPtVerifyDownlinkAddr_Type(TruthValue):
    """Custom type cgprsAccPtVerifyDownlinkAddr based on TruthValue"""
    defaultValue = 2


_CgprsAccPtVerifyDownlinkAddr_Type.__name__ = "TruthValue"
_CgprsAccPtVerifyDownlinkAddr_Object = MibTableColumn
cgprsAccPtVerifyDownlinkAddr = _CgprsAccPtVerifyDownlinkAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 3, 1, 33),
    _CgprsAccPtVerifyDownlinkAddr_Type()
)
cgprsAccPtVerifyDownlinkAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtVerifyDownlinkAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtVerifyDownlinkAddr.setDescription("This object indicates that the Gateway is programmed to check and reject all downstream packets with same source and destination. When the value is set to 'true', the Gateway check and reject all downstream packets with same source and destination and 'false' means this feature is disabled.")
_CgprsAccPtGenServerConfigs_ObjectIdentity = ObjectIdentity
cgprsAccPtGenServerConfigs = _CgprsAccPtGenServerConfigs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4)
)
_CgprsAccPtGenServerConfigTable_Object = MibTable
cgprsAccPtGenServerConfigTable = _CgprsAccPtGenServerConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtGenServerConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGenServerConfigTable.setDescription("Each column in this table represent IP address of different generic servers, for example: DNS, NetBIOS, configured on the APN.")
_CgprsAccPtGenServerConfigEntry_Object = MibTableRow
cgprsAccPtGenServerConfigEntry = _CgprsAccPtGenServerConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtGenServerConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGenServerConfigEntry.setDescription("An entry in cgprsAccPtGenServerConfigTable.")
_CgprsAccPtDnsServerAddrType_Type = InetAddressType
_CgprsAccPtDnsServerAddrType_Object = MibTableColumn
cgprsAccPtDnsServerAddrType = _CgprsAccPtDnsServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1, 1),
    _CgprsAccPtDnsServerAddrType_Type()
)
cgprsAccPtDnsServerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDnsServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDnsServerAddrType.setDescription("This object indicates the type of Internet address by which cgprsAccPtPriDnsServer and cgprsAccPtSecDnsServer are reachable. DNS addresses to be sent to the MS can come from DHCP server or RADIUS server based on IP address allocation scheme chosen by cgprsAccPtIpAddressPool. The IP address configured to cgprsAccPtPriDnsServer and cgprsAccPtSecDnsServer will be sent to MS only when - DHCP/RADIUS servers does not return any DNS address. - local address pool is used for IP address allocation for MS.")
_CgprsAccPtPriDnsServer_Type = InetAddress
_CgprsAccPtPriDnsServer_Object = MibTableColumn
cgprsAccPtPriDnsServer = _CgprsAccPtPriDnsServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1, 2),
    _CgprsAccPtPriDnsServer_Type()
)
cgprsAccPtPriDnsServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPriDnsServer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPriDnsServer.setDescription("This object specifies the IP address of the primary DNS server that will be sent to MS.")
_CgprsAccPtSecDnsServer_Type = InetAddress
_CgprsAccPtSecDnsServer_Object = MibTableColumn
cgprsAccPtSecDnsServer = _CgprsAccPtSecDnsServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1, 3),
    _CgprsAccPtSecDnsServer_Type()
)
cgprsAccPtSecDnsServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtSecDnsServer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSecDnsServer.setDescription("This object specifies the IP address of the secondary DNS server that will be sent to MS. A secondary server can be configured only if primary exists.")
_CgprsAccPtNetbiosServerAddrType_Type = InetAddressType
_CgprsAccPtNetbiosServerAddrType_Object = MibTableColumn
cgprsAccPtNetbiosServerAddrType = _CgprsAccPtNetbiosServerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1, 4),
    _CgprsAccPtNetbiosServerAddrType_Type()
)
cgprsAccPtNetbiosServerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtNetbiosServerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtNetbiosServerAddrType.setDescription("This object indicates the type of Internet address by which cgprsAccPtPriNetbiosServer and cgprsAccPtSecNetbiosServer are reachable. NBNS addresses to be sent to the MS can come from DHCP server or RADIUS server based on IP address allocation scheme chosen by cgprsAccPtIpAddressPool. The IP address configured to cgprsAccPtPriNetbiosServer and cgprsAccPtSecNetbiosServer will be sent to MS only when - DHCP/RADIUS servers does not return any NBNS address. - local address pool is used for IP address allocation for MS.")
_CgprsAccPtPriNetbiosServer_Type = InetAddress
_CgprsAccPtPriNetbiosServer_Object = MibTableColumn
cgprsAccPtPriNetbiosServer = _CgprsAccPtPriNetbiosServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1, 5),
    _CgprsAccPtPriNetbiosServer_Type()
)
cgprsAccPtPriNetbiosServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPriNetbiosServer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPriNetbiosServer.setDescription("This object specifies the IP address of the primary NetBIOS name server(NBNS) that will be sent to MS.")
_CgprsAccPtSecNetbiosServer_Type = InetAddress
_CgprsAccPtSecNetbiosServer_Object = MibTableColumn
cgprsAccPtSecNetbiosServer = _CgprsAccPtSecNetbiosServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 4, 1, 1, 6),
    _CgprsAccPtSecNetbiosServer_Type()
)
cgprsAccPtSecNetbiosServer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtSecNetbiosServer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSecNetbiosServer.setDescription("This object specifies the IP address of the secondary NetBIOS name server(NBNS) that will be sent to MS. A secondary server can be configured only if primary exists.")
_CgprsAccPtImsConfigs_ObjectIdentity = ObjectIdentity
cgprsAccPtImsConfigs = _CgprsAccPtImsConfigs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5)
)
_CgprsAccPtImsConfigTable_Object = MibTable
cgprsAccPtImsConfigTable = _CgprsAccPtImsConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtImsConfigTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtImsConfigTable.setReference("3GPP TS 29.207: Policy Control over Go interface.")
if mibBuilder.loadTexts:
    cgprsAccPtImsConfigTable.setDescription("IP Multimedia Subsystem(IMS) has been introduced in 3GPP release 5 for the provision of multimedia services. The Gateway terminates the GPRS Bearer to carry IMS signaling and traffic. It communicates with Policy Decision Function(PDF) over the Go interface and acts as a Policy Enforcement Point(PEP) to enforce QoS per media flows using COPS protocol. This table represents various parameters required to support IMS. This table is deprecated as IMS is not supported from GGSN 5.0 release onwards.")
_CgprsAccPtImsConfigEntry_Object = MibTableRow
cgprsAccPtImsConfigEntry = _CgprsAccPtImsConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtImsConfigEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtImsConfigEntry.setDescription("An entry in cgprsAccPtImsConfigTable")


class _CgprsAccPtImsEnable_Type(Bits):
    """Custom type cgprsAccPtImsEnable based on Bits"""
    defaultBinValue = "1"

    namedValues = NamedValues(
        *(("disable", 0),
          ("enable", 1),
          ("exclusive", 2),
          ("transformPrimary", 3))
    )

_CgprsAccPtImsEnable_Type.__name__ = "Bits"
_CgprsAccPtImsEnable_Object = MibTableColumn
cgprsAccPtImsEnable = _CgprsAccPtImsEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1, 1, 1),
    _CgprsAccPtImsEnable_Type()
)
cgprsAccPtImsEnable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtImsEnable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtImsEnable.setDescription("This object indicates whether IMS traffic, both signaling and data, is allowed on this APN. When set to disable - IMS traffic is not allowed. enable - IMS traffic is allowed. exclusive - Only IMS traffic is allowed, non-IMS traffic will be rejected. transformPrimary - non IMS traffic will be allowed but all the rules applicable to IMS traffic will also apply, for example. ACL's. The options 'exclusive' and 'transformPrimary' are mutually exclusive and can be set only when IMS is enabled, i.e., when 'enable' is set.")


class _CgprsAccPtPCscfGroupName_Type(SnmpAdminString):
    """Custom type cgprsAccPtPCscfGroupName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 100),
    )


_CgprsAccPtPCscfGroupName_Type.__name__ = "SnmpAdminString"
_CgprsAccPtPCscfGroupName_Object = MibTableColumn
cgprsAccPtPCscfGroupName = _CgprsAccPtPCscfGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1, 1, 2),
    _CgprsAccPtPCscfGroupName_Type()
)
cgprsAccPtPCscfGroupName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtPCscfGroupName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtPCscfGroupName.setDescription("This object represents the Proxy-CSCF server group that will be used by this APN. Proxy-CSCF server group contains list of Proxy-CSCF addresses which will be provided to MS(UE) in response to a PDP contexts for which P-CSCF address request field is set in PCO.")


class _CgprsAccPtImsSigAccGroupIn_Type(AccessControlListOrZero):
    """Custom type cgprsAccPtImsSigAccGroupIn based on AccessControlListOrZero"""
    defaultValue = 0


_CgprsAccPtImsSigAccGroupIn_Type.__name__ = "AccessControlListOrZero"
_CgprsAccPtImsSigAccGroupIn_Object = MibTableColumn
cgprsAccPtImsSigAccGroupIn = _CgprsAccPtImsSigAccGroupIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1, 1, 3),
    _CgprsAccPtImsSigAccGroupIn_Type()
)
cgprsAccPtImsSigAccGroupIn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtImsSigAccGroupIn.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtImsSigAccGroupIn.setDescription("This object represents the access list that will be applied to all the IMS signaling PDP context received by this APN from the PDN for forwarding towards a MS. An IMS signaling PDP context will have IMS signaling flag set in the PCO field.")


class _CgprsAccPtImsSigAccGroupOut_Type(AccessControlListOrZero):
    """Custom type cgprsAccPtImsSigAccGroupOut based on AccessControlListOrZero"""
    defaultValue = 0


_CgprsAccPtImsSigAccGroupOut_Type.__name__ = "AccessControlListOrZero"
_CgprsAccPtImsSigAccGroupOut_Object = MibTableColumn
cgprsAccPtImsSigAccGroupOut = _CgprsAccPtImsSigAccGroupOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1, 1, 4),
    _CgprsAccPtImsSigAccGroupOut_Type()
)
cgprsAccPtImsSigAccGroupOut.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtImsSigAccGroupOut.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtImsSigAccGroupOut.setDescription("This object represents the access list that will be applied to all the IMS signaling PDP context received by this APN from a MS for forwarding towards PDN. An IMS signaling PDP context will have IMS signaling flag set in the PCO field.")


class _CgprsAccPtRejNonImsPdp_Type(TruthValue):
    """Custom type cgprsAccPtRejNonImsPdp based on TruthValue"""
    defaultValue = 2


_CgprsAccPtRejNonImsPdp_Type.__name__ = "TruthValue"
_CgprsAccPtRejNonImsPdp_Object = MibTableColumn
cgprsAccPtRejNonImsPdp = _CgprsAccPtRejNonImsPdp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 5, 1, 1, 5),
    _CgprsAccPtRejNonImsPdp_Type()
)
cgprsAccPtRejNonImsPdp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRejNonImsPdp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtRejNonImsPdp.setDescription("This object represents the action to be taken on a non IMS PDP context, when cgprsAccPtImsEnable is set to 'true' on this APN. When this object is set to 'true', respective PDP context activation will be rejected. When set to 'false', PDP activation will be based on the QoS negotiation.")
_CgprsAccPtChargingParams_ObjectIdentity = ObjectIdentity
cgprsAccPtChargingParams = _CgprsAccPtChargingParams_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6)
)
_CgprsAccPtChgProfTable_Object = MibTable
cgprsAccPtChgProfTable = _CgprsAccPtChgProfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtChgProfTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfTable.setReference("3GPP TS 32.215 V5.2.0 Charging data description for the Packet Switched domain(Release 4).")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfTable.setDescription("Charging characteristics is a parameter that allows the operator to apply different charging methods on a per PDP or Bearer basis. Each charging profile is associated with an index, set of charging parameters like subscriber category, volume limit trigger, etc., details of the same is outside the scope of the MIB and are defined in CISCO-GPRS-CHARGING-MIB. Charging characteristics can be received from MME or SGSN as an Information Element in the create PDP/Bearer request or defaults can be configured at the Gateway and/or APN level. This table represents the charging profiles that can be applied to different type of mobile subscribers on an APN. The Gateway level configurations are dealt in CISCO-GPRS-CHARGING-MIB.")
_CgprsAccPtChgProfEntry_Object = MibTableRow
cgprsAccPtChgProfEntry = _CgprsAccPtChgProfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6, 1, 1)
)
cgprsAccPtChgProfEntry.setIndexNames(
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIndex"),
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsType"),
)
if mibBuilder.loadTexts:
    cgprsAccPtChgProfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfEntry.setDescription("An entry in cgprsAccPtChgProfTable.")


class _CgprsAccPtMsType_Type(Integer32):
    """Custom type cgprsAccPtMsType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("all", 1),
          ("home", 2),
          ("roaming", 3),
          ("roamingTrusted", 4),
          ("visiting", 5),
          ("visitingTrusted", 6))
    )


_CgprsAccPtMsType_Type.__name__ = "Integer32"
_CgprsAccPtMsType_Object = MibTableColumn
cgprsAccPtMsType = _CgprsAccPtMsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6, 1, 1, 1),
    _CgprsAccPtMsType_Type()
)
cgprsAccPtMsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtMsType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsType.setDescription("This object represents the type of MS to which the charging profile selected by cgprsAccPtChgProfile is applied on this APN. Different types of MS - A roaming MS belongs to a MME/SGSN of a different PLMN. A visitor MS is one whose IMSI value belongs to a different PLMN. A home MS is neither roamer nor visitor, i.e., IMSI and MME/SGSN corresponds to same PLMN. A roamer/visitor is said to be Trusted/Friendly if the different PLMN is a trusted/friendly PLMN.")
_CgprsAccPtChgProfile_Type = Unsigned32
_CgprsAccPtChgProfile_Object = MibTableColumn
cgprsAccPtChgProfile = _CgprsAccPtChgProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6, 1, 1, 2),
    _CgprsAccPtChgProfile_Type()
)
cgprsAccPtChgProfile.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfile.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfile.setDescription("This object represents the charging profile number to be applied to MS denoted by cgprsAccPtMsType on this APN. Details of charging profile parameters are outside the scope of this MIB and are covered by CISCO-GPRS-CHARGING-MIB. This object is mandatory while creating a row. The current valid values are 1 to 255.")


class _CgprsAccPtChgProfOverride_Type(TruthValue):
    """Custom type cgprsAccPtChgProfOverride based on TruthValue"""
    defaultValue = 1


_CgprsAccPtChgProfOverride_Type.__name__ = "TruthValue"
_CgprsAccPtChgProfOverride_Object = MibTableColumn
cgprsAccPtChgProfOverride = _CgprsAccPtChgProfOverride_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6, 1, 1, 3),
    _CgprsAccPtChgProfOverride_Type()
)
cgprsAccPtChgProfOverride.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfOverride.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfOverride.setDescription("This object specifies whether charging characteristics value supplied by MME or SGSN will be ignored and the values supplied in this table are used. When this object is set to 'true', the value supplied by MME or SGSN will be ignored.")
_CgprsAccPtChgProfRowStatus_Type = RowStatus
_CgprsAccPtChgProfRowStatus_Object = MibTableColumn
cgprsAccPtChgProfRowStatus = _CgprsAccPtChgProfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 6, 1, 1, 4),
    _CgprsAccPtChgProfRowStatus_Type()
)
cgprsAccPtChgProfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChgProfRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. To create a row, set this object to 'createAndGo'. To delete a row, set this object to 'destroy'.")
_CgprsAccPtCacConfigs_ObjectIdentity = ObjectIdentity
cgprsAccPtCacConfigs = _CgprsAccPtCacConfigs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 7)
)
_CgprsAccPtCacTable_Object = MibTable
cgprsAccPtCacTable = _CgprsAccPtCacTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtCacTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCacTable.setDescription("Call Admission Control(CAC) on the Gateway ensures that required network resources are available for real-time data traffic, such as voice, video, etc., and to support establishment and modification of the QoS parameters by signaling and negotiating during PDP or Bearer context activation procedure and modification procedure. CAC performs this by examining various QoS parameters like traffic class, maximum bit rate and guaranteed bit rate for both uplink and downlink received from the MME or SGSN with the local configured parameters or policy received from Policy Decision Function(PDF). This table represents various parameters required to support CAC.")
_CgprsAccPtCacEntry_Object = MibTableRow
cgprsAccPtCacEntry = _CgprsAccPtCacEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 7, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtCacEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCacEntry.setDescription("An entry in cgprsAccPtCacTable.")


class _CgprsAccPtCacPolicyName_Type(SnmpAdminString):
    """Custom type cgprsAccPtCacPolicyName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CgprsAccPtCacPolicyName_Type.__name__ = "SnmpAdminString"
_CgprsAccPtCacPolicyName_Object = MibTableColumn
cgprsAccPtCacPolicyName = _CgprsAccPtCacPolicyName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 7, 1, 1, 1),
    _CgprsAccPtCacPolicyName_Type()
)
cgprsAccPtCacPolicyName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtCacPolicyName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCacPolicyName.setDescription("This object represents the local policy name that will be used by CAC for the PDP's or Bearer's pertaining to this APN. Details of QoS parameters pertaining to a CAC policy are out of scope of this MIB and are covered in CISCO-GGSN-QOS-MIB. A zero-length string denotes that no policy is configured.")


class _CgprsAccPtCacUpStrBandWidthPool_Type(SnmpAdminString):
    """Custom type cgprsAccPtCacUpStrBandWidthPool based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CgprsAccPtCacUpStrBandWidthPool_Type.__name__ = "SnmpAdminString"
_CgprsAccPtCacUpStrBandWidthPool_Object = MibTableColumn
cgprsAccPtCacUpStrBandWidthPool = _CgprsAccPtCacUpStrBandWidthPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 7, 1, 1, 2),
    _CgprsAccPtCacUpStrBandWidthPool_Type()
)
cgprsAccPtCacUpStrBandWidthPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtCacUpStrBandWidthPool.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCacUpStrBandWidthPool.setDescription("A Bandwidth pool is a user defined pool with bandwidth pre-allocation details like amount of available bandwidth, percent of bandwidth available to a specific traffic class. CAC uses this information during PDP or Bearer context activation and modification procedures. This object represents the name of the bandwidth pool used for upstream traffic. Configuration of the bandwidth pool is covered in CISCO-GGSN-QOS-MIB. A zero-length string denotes that no policy is configured.")


class _CgprsAccPtCacDnStrBandWidthPool_Type(SnmpAdminString):
    """Custom type cgprsAccPtCacDnStrBandWidthPool based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 40),
    )


_CgprsAccPtCacDnStrBandWidthPool_Type.__name__ = "SnmpAdminString"
_CgprsAccPtCacDnStrBandWidthPool_Object = MibTableColumn
cgprsAccPtCacDnStrBandWidthPool = _CgprsAccPtCacDnStrBandWidthPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 7, 1, 1, 3),
    _CgprsAccPtCacDnStrBandWidthPool_Type()
)
cgprsAccPtCacDnStrBandWidthPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtCacDnStrBandWidthPool.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCacDnStrBandWidthPool.setDescription("This object represents the name of the bandwidth pool used for downstream traffic. Configuration of the bandwidth pool is covered in CISCO-GGSN-QOS-MIB. A zero-length string denotes that no policy is configured.")
_CgprsAccPtRouteProbeConfigs_ObjectIdentity = ObjectIdentity
cgprsAccPtRouteProbeConfigs = _CgprsAccPtRouteProbeConfigs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8)
)
_CgprsAccPtRouteProbeTable_Object = MibTable
cgprsAccPtRouteProbeTable = _CgprsAccPtRouteProbeTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtRouteProbeTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRouteProbeTable.setDescription("Route probe feature enables the Gateway to send out a route probe packet to a configured destination after a successful PDP or Bearer activation procedure. The source IP address of the packet would be the IP address of the PDP or Bearer context. This table represents various parameters set in the route probe packet. At this point, UDP packets will be sent, a new column will be added to represent the protocol when the support is extended to other protocols.")
_CgprsAccPtRouteProbeEntry_Object = MibTableRow
cgprsAccPtRouteProbeEntry = _CgprsAccPtRouteProbeEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtRouteProbeEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRouteProbeEntry.setDescription("An entry in cgprsAccPtRouteProbeTable.")
_CgprsAccPtRpDestAddrType_Type = InetAddressType
_CgprsAccPtRpDestAddrType_Object = MibTableColumn
cgprsAccPtRpDestAddrType = _CgprsAccPtRpDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1, 1, 1),
    _CgprsAccPtRpDestAddrType_Type()
)
cgprsAccPtRpDestAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRpDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRpDestAddrType.setDescription("This object indicates the type of Internet address by which cgprsAccPtRpDestAddr is reachable.")
_CgprsAccPtRpDestAddr_Type = InetAddress
_CgprsAccPtRpDestAddr_Object = MibTableColumn
cgprsAccPtRpDestAddr = _CgprsAccPtRpDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1, 1, 2),
    _CgprsAccPtRpDestAddr_Type()
)
cgprsAccPtRpDestAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRpDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRpDestAddr.setDescription("This object specifies the destination IP address to which the route probe packet needs to be sent.")


class _CgprsAccPtRpProtocol_Type(Integer32):
    """Custom type cgprsAccPtRpProtocol based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("udp", 1),
          ("icmp", 2))
    )


_CgprsAccPtRpProtocol_Type.__name__ = "Integer32"
_CgprsAccPtRpProtocol_Object = MibTableColumn
cgprsAccPtRpProtocol = _CgprsAccPtRpProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1, 1, 3),
    _CgprsAccPtRpProtocol_Type()
)
cgprsAccPtRpProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRpProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRpProtocol.setDescription("This objects specifies the protocol type of route probe packet. This object can be set only after cgprsAccPtRpDestAddr is being set.")


class _CgprsAccPtRpDestPort_Type(InetPortNumber):
    """Custom type cgprsAccPtRpDestPort based on InetPortNumber"""
    defaultValue = 9


_CgprsAccPtRpDestPort_Type.__name__ = "InetPortNumber"
_CgprsAccPtRpDestPort_Object = MibTableColumn
cgprsAccPtRpDestPort = _CgprsAccPtRpDestPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1, 1, 4),
    _CgprsAccPtRpDestPort_Type()
)
cgprsAccPtRpDestPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRpDestPort.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRpDestPort.setDescription("This object specifies the destination port number of the route probe packet when cgprsAccPtRpProtocol is set to 'udp'. This object can be set only after cgprsAccPtRpDestAddr is being set.")


class _CgprsAccPtRpTtl_Type(Unsigned32):
    """Custom type cgprsAccPtRpTtl based on Unsigned32"""
    defaultValue = 255

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_CgprsAccPtRpTtl_Type.__name__ = "Unsigned32"
_CgprsAccPtRpTtl_Object = MibTableColumn
cgprsAccPtRpTtl = _CgprsAccPtRpTtl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 8, 1, 1, 5),
    _CgprsAccPtRpTtl_Type()
)
cgprsAccPtRpTtl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtRpTtl.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRpTtl.setUnits("seconds")
if mibBuilder.loadTexts:
    cgprsAccPtRpTtl.setDescription("This object specifies the TTL value set in the route probe packet. This object can be set only after cgprsAccPtRpDestAddr is being set.")
_CgprsAccPtIpv6Configs_ObjectIdentity = ObjectIdentity
cgprsAccPtIpv6Configs = _CgprsAccPtIpv6Configs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9)
)
_CgprsAccPtIpv6Table_Object = MibTable
cgprsAccPtIpv6Table = _CgprsAccPtIpv6Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Table.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Table.setDescription("The Gateway supports IPv6 PDP or Bearer type and its user traffic. It will provide the IPv6 prefix and interface identifier to the MS; generate IPv6 PDP or Bearer address in the appropriate charging records and AAA accounting record. This table represents various parameters required to support IPv6 PDP or Bearer under APN.")
_CgprsAccPtIpv6Entry_Object = MibTableRow
cgprsAccPtIpv6Entry = _CgprsAccPtIpv6Entry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Entry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Entry.setDescription("An entry in cgprsAccPtIpv6Table. The agent can create/destroy/modify a profile as a result of actions from the local console. The table objects can be modified, when the RowStatus is active. The entries in this table are stored in NVRAM when the agent writes the configuration to memory before restart.")
_CgprsAccPtIpv6BaseVTemplate_Type = Unsigned32
_CgprsAccPtIpv6BaseVTemplate_Object = MibTableColumn
cgprsAccPtIpv6BaseVTemplate = _CgprsAccPtIpv6BaseVTemplate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 1),
    _CgprsAccPtIpv6BaseVTemplate_Type()
)
cgprsAccPtIpv6BaseVTemplate.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6BaseVTemplate.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6BaseVTemplate.setDescription("This object specifies the base virtual template for an APN. To create a sub-interface for each PDP or Bearer, a base virtual-template needs to be configured so that virtual-access interface can be cloned from it. Many APN can share one base virtual-template. But one APN can only use one base virtual-template. This object must be set to appropriate value for IPv6 APN i.e., when the object cgprsAccPtIpv6Enable or cgprsAccPtIpv6Exclusive is set to 'true'.")
_CgprsAccPtIpv6DnsAddrType_Type = InetAddressType
_CgprsAccPtIpv6DnsAddrType_Object = MibTableColumn
cgprsAccPtIpv6DnsAddrType = _CgprsAccPtIpv6DnsAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 2),
    _CgprsAccPtIpv6DnsAddrType_Type()
)
cgprsAccPtIpv6DnsAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DnsAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DnsAddrType.setDescription("This object specifies the type of cgprsAccPtIpv6DnsPriAddress and cgprsAccPtIpv6DnsSecAddress. DNS addresses to be sent to the MS can come from DHCP server or RADIUS server based on IP address allocation scheme chosen by cgprsAccPtIpv6AddrPool. The IP address configured to cgprsAccPtIpv6DnsPriAddress and cgprsAccPtIpv6DnsSecAddress will be sent to MS only when - DHCP/RADIUS servers does not return any DNS address. - local address pool is used for IP address allocation for MS.")
_CgprsAccPtIpv6DnsPriAddress_Type = InetAddress
_CgprsAccPtIpv6DnsPriAddress_Object = MibTableColumn
cgprsAccPtIpv6DnsPriAddress = _CgprsAccPtIpv6DnsPriAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 3),
    _CgprsAccPtIpv6DnsPriAddress_Type()
)
cgprsAccPtIpv6DnsPriAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DnsPriAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DnsPriAddress.setDescription("This object specifies the IPv6 address of the primary DNS server that will be sent to MS.")
_CgprsAccPtIpv6DnsSecAddress_Type = InetAddress
_CgprsAccPtIpv6DnsSecAddress_Object = MibTableColumn
cgprsAccPtIpv6DnsSecAddress = _CgprsAccPtIpv6DnsSecAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 4),
    _CgprsAccPtIpv6DnsSecAddress_Type()
)
cgprsAccPtIpv6DnsSecAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DnsSecAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DnsSecAddress.setDescription("This object specifies the IPv6 address of the secondary DNS server that will be sent to MS. This object can be configured only after configuring the primary DNS address(cgprsAccPtIpv6DnsPriAddress).")
_CgprsAccPtIpv6Enable_Type = TruthValue
_CgprsAccPtIpv6Enable_Object = MibTableColumn
cgprsAccPtIpv6Enable = _CgprsAccPtIpv6Enable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 5),
    _CgprsAccPtIpv6Enable_Type()
)
cgprsAccPtIpv6Enable.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Enable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Enable.setDescription("This object specifies whether the APN supports IPv6 PDP or Bearer. The Gateway supports dual stack APN. Both IPv6 and IPv4 PDP or Bearer can be created for the same APN.")
_CgprsAccPtIpv6Exclusive_Type = TruthValue
_CgprsAccPtIpv6Exclusive_Object = MibTableColumn
cgprsAccPtIpv6Exclusive = _CgprsAccPtIpv6Exclusive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 6),
    _CgprsAccPtIpv6Exclusive_Type()
)
cgprsAccPtIpv6Exclusive.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Exclusive.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Exclusive.setDescription("This object specifies whether the APN supports only IPv6 PDPs or Bearers.")
_CgprsAccPtIpv6AccessGroupDown_Type = AccessControlListName
_CgprsAccPtIpv6AccessGroupDown_Object = MibTableColumn
cgprsAccPtIpv6AccessGroupDown = _CgprsAccPtIpv6AccessGroupDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 7),
    _CgprsAccPtIpv6AccessGroupDown_Type()
)
cgprsAccPtIpv6AccessGroupDown.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AccessGroupDown.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AccessGroupDown.setDescription("This object specifies the name of the access list applied to all the traffic received by this APN from the PDN, for forwarding towards a MS.")
_CgprsAccPtIpv6AccessGroupUp_Type = AccessControlListName
_CgprsAccPtIpv6AccessGroupUp_Object = MibTableColumn
cgprsAccPtIpv6AccessGroupUp = _CgprsAccPtIpv6AccessGroupUp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 8),
    _CgprsAccPtIpv6AccessGroupUp_Type()
)
cgprsAccPtIpv6AccessGroupUp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AccessGroupUp.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AccessGroupUp.setDescription("This object specifies the name of the access list applied to all the traffic received by this APN from a MS, for forwarding towards PDN.")


class _CgprsAccPtIpv6AddrPool_Type(Integer32):
    """Custom type cgprsAccPtIpv6AddrPool based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("global", 1),
          ("dhcp", 2),
          ("disable", 3),
          ("local", 4),
          ("radius", 5))
    )


_CgprsAccPtIpv6AddrPool_Type.__name__ = "Integer32"
_CgprsAccPtIpv6AddrPool_Object = MibTableColumn
cgprsAccPtIpv6AddrPool = _CgprsAccPtIpv6AddrPool_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 9),
    _CgprsAccPtIpv6AddrPool_Type()
)
cgprsAccPtIpv6AddrPool.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AddrPool.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AddrPool.setDescription("This object specifies a dynamic address allocation method followed by this access point. - 'global', which indicates that no method is defined specifically to this access point and the DHCP or radius server configured for this Gateway under AAA configurations will be used to allocation a dynamic IPv6 address to the user. - 'dhcp', which indicates that the DHCP server will be used. - 'radius', which indicates that the radius server will be used. - 'disable', which indicates that dynamic address allocation is disabled. - 'local', indicates that local address pool configured on the Gateway is going to be used. cgprsAccPtIpv6AddrLocalPoolName denotes the name of the corresponding address pool.")
_CgprsAccPtIpv6AddrLocalPoolName_Type = SnmpAdminString
_CgprsAccPtIpv6AddrLocalPoolName_Object = MibTableColumn
cgprsAccPtIpv6AddrLocalPoolName = _CgprsAccPtIpv6AddrLocalPoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 10),
    _CgprsAccPtIpv6AddrLocalPoolName_Type()
)
cgprsAccPtIpv6AddrLocalPoolName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AddrLocalPoolName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AddrLocalPoolName.setDescription("This object specifies the name of the local address pool used when cgprsAccPtIpv6AddrPool is set to 'local'.")


class _CgprsAccPtIpv6Redirect_Type(Integer32):
    """Custom type cgprsAccPtIpv6Redirect based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("all", 1),
          ("intermobile", 2))
    )


_CgprsAccPtIpv6Redirect_Type.__name__ = "Integer32"
_CgprsAccPtIpv6Redirect_Object = MibTableColumn
cgprsAccPtIpv6Redirect = _CgprsAccPtIpv6Redirect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 11),
    _CgprsAccPtIpv6Redirect_Type()
)
cgprsAccPtIpv6Redirect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Redirect.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Redirect.setDescription("This object specifies the traffic redirection in an APN. - 'none', indicates that, traffic will not be redirected i.e., the traffic will get switched through the Gateway without going through any Gi interface. - 'intermobile', when this redirection is active on an APN, before downstream packets exit the Gateway, they are screened to see if they come from other GTP tunnels. If so, packets won't be GTP-tunneled downstream, but will get redirected to the device specified by the object cgprsAccPtIpv6RedirectAddr. - 'all', when this redirection is active on an APN, redirect all packets to a specified destination, given by the object cgprsAccPtIpv6RedirectAddr, regardless whether the destination address belongs to a MS on the same Gateway or not.")
_CgprsAccPtIpv6RedirectAddrType_Type = InetAddressType
_CgprsAccPtIpv6RedirectAddrType_Object = MibTableColumn
cgprsAccPtIpv6RedirectAddrType = _CgprsAccPtIpv6RedirectAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 12),
    _CgprsAccPtIpv6RedirectAddrType_Type()
)
cgprsAccPtIpv6RedirectAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6RedirectAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6RedirectAddrType.setDescription("This object specifies the type of cgprsAccPtIpv6RedirectAddr.")
_CgprsAccPtIpv6RedirectAddr_Type = InetAddress
_CgprsAccPtIpv6RedirectAddr_Object = MibTableColumn
cgprsAccPtIpv6RedirectAddr = _CgprsAccPtIpv6RedirectAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 13),
    _CgprsAccPtIpv6RedirectAddr_Type()
)
cgprsAccPtIpv6RedirectAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6RedirectAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6RedirectAddr.setDescription("This object specifies the Internet address of the device to which traffic will be re-directed.")


class _CgprsAccPtIpv6SecurityVerifySrc_Type(TruthValue):
    """Custom type cgprsAccPtIpv6SecurityVerifySrc based on TruthValue"""
    defaultValue = 2


_CgprsAccPtIpv6SecurityVerifySrc_Type.__name__ = "TruthValue"
_CgprsAccPtIpv6SecurityVerifySrc_Object = MibTableColumn
cgprsAccPtIpv6SecurityVerifySrc = _CgprsAccPtIpv6SecurityVerifySrc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 14),
    _CgprsAccPtIpv6SecurityVerifySrc_Type()
)
cgprsAccPtIpv6SecurityVerifySrc.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6SecurityVerifySrc.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6SecurityVerifySrc.setDescription("When this object is set to 'true', the Gateway will check the upstream TPDU source address against the address previously assigned to this user. If the addresses are different, the TPDU is dropped. This check will enable the Gateway to restrict the users with fake identity. When the object is set to 'false', the Gateway will not perform any checking on the upstream TPDU for the source address.")


class _CgprsAccPtIpv6SecurityVerifyDst_Type(TruthValue):
    """Custom type cgprsAccPtIpv6SecurityVerifyDst based on TruthValue"""
    defaultValue = 2


_CgprsAccPtIpv6SecurityVerifyDst_Type.__name__ = "TruthValue"
_CgprsAccPtIpv6SecurityVerifyDst_Object = MibTableColumn
cgprsAccPtIpv6SecurityVerifyDst = _CgprsAccPtIpv6SecurityVerifyDst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 15),
    _CgprsAccPtIpv6SecurityVerifyDst_Type()
)
cgprsAccPtIpv6SecurityVerifyDst.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6SecurityVerifyDst.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6SecurityVerifyDst.setDescription("When this object is set to 'true', the Gateway will check the upstream TPDU destination address against the range of IP addresses reserved for PLMN devices. If there is a match, the TPDU is dropped. This check would enable the Gateway to protect the GPRS network from some hacker who may try to flood the Gateway and PLMN nodes with intense data traffic. When the object is set to 'false', the Gateway will not perform any checking on the upstream TPDU for the destination address.")
_CgprsAccPtIpv6AddrAllocations_Type = Gauge32
_CgprsAccPtIpv6AddrAllocations_Object = MibTableColumn
cgprsAccPtIpv6AddrAllocations = _CgprsAccPtIpv6AddrAllocations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 16),
    _CgprsAccPtIpv6AddrAllocations_Type()
)
cgprsAccPtIpv6AddrAllocations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AddrAllocations.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6AddrAllocations.setDescription("This object indicates the total number of IPv6 addresses currently allocated to user.")
_CgprsAccPtDhcpv6ProxClientIntf_Type = InterfaceIndexOrZero
_CgprsAccPtDhcpv6ProxClientIntf_Object = MibTableColumn
cgprsAccPtDhcpv6ProxClientIntf = _CgprsAccPtDhcpv6ProxClientIntf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 17),
    _CgprsAccPtDhcpv6ProxClientIntf_Type()
)
cgprsAccPtDhcpv6ProxClientIntf.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxClientIntf.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxClientIntf.setDescription("The object indicates the interface index, of the interface which is to be used for DHCPv6 request multicasting.")
_CgprsAccptDhcpv6RapidCommit_Type = TruthValue
_CgprsAccptDhcpv6RapidCommit_Object = MibTableColumn
cgprsAccptDhcpv6RapidCommit = _CgprsAccptDhcpv6RapidCommit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 18),
    _CgprsAccptDhcpv6RapidCommit_Type()
)
cgprsAccptDhcpv6RapidCommit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccptDhcpv6RapidCommit.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccptDhcpv6RapidCommit.setDescription("This object indicates that whether DHCPv6 rapid-commit feature is enabled for this APN.")


class _CgprsAccptDhcpv6PoolName_Type(SnmpAdminString):
    """Custom type cgprsAccptDhcpv6PoolName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CgprsAccptDhcpv6PoolName_Type.__name__ = "SnmpAdminString"
_CgprsAccptDhcpv6PoolName_Object = MibTableColumn
cgprsAccptDhcpv6PoolName = _CgprsAccptDhcpv6PoolName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 9, 1, 1, 19),
    _CgprsAccptDhcpv6PoolName_Type()
)
cgprsAccptDhcpv6PoolName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccptDhcpv6PoolName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccptDhcpv6PoolName.setDescription("This object represents the IPV6 DHCP pool-name configured for this APN.")
_CgprsAccPtCsgGroupTable_Object = MibTable
cgprsAccPtCsgGroupTable = _CgprsAccPtCsgGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 10)
)
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupTable.setDescription("This table contains the list of CSG Groups configured on this APN.")
_CgprsAccPtCsgGroupEntry_Object = MibTableRow
cgprsAccPtCsgGroupEntry = _CgprsAccPtCsgGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 10, 1)
)
cgprsAccPtCsgGroupEntry.setIndexNames(
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIndex"),
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCsgGroupName"),
)
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupEntry.setDescription("An Entry contains the CSG Group name configured under the access point entry with index cgprsAccPtIndex. The agent can create/destroy a CSG group under access point.")
_CgprsAccPtCsgGroupName_Type = SnmpAdminString
_CgprsAccPtCsgGroupName_Object = MibTableColumn
cgprsAccPtCsgGroupName = _CgprsAccPtCsgGroupName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 10, 1, 1),
    _CgprsAccPtCsgGroupName_Type()
)
cgprsAccPtCsgGroupName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupName.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupName.setReference("cGgsnSACsgGroupName is defined in CISCO-GGSN-SERVICE-AWARE-MIB.")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupName.setDescription("This object specifies CSG Group name to use to communicate with the CSG server in an access point configuration. The value must be same as an entry in cGgsnSACsgTable identified by cGgsnSACsgGroupName.")
_CgprsAccPtCsgGroupRowStatus_Type = RowStatus
_CgprsAccPtCsgGroupRowStatus_Object = MibTableColumn
cgprsAccPtCsgGroupRowStatus = _CgprsAccPtCsgGroupRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 1, 10, 1, 2),
    _CgprsAccPtCsgGroupRowStatus_Type()
)
cgprsAccPtCsgGroupRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCsgGroupRowStatus.setDescription("This object is used to create a new row or delete an existing row in this table. This object must be set to 'creatAndGo' to create an entry and set to 'destroy' to delete an entry. The value in any column may be modified any time even the value of this entry rowStatus object is 'active'.")
_CiscoGprsAccPtCfgNotifInfo_ObjectIdentity = ObjectIdentity
ciscoGprsAccPtCfgNotifInfo = _CiscoGprsAccPtCfgNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2)
)
_CgprsAccPtCfgNotifHistTable_Object = MibTable
cgprsAccPtCfgNotifHistTable = _CgprsAccPtCfgNotifHistTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifHistTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifHistTable.setDescription("This table contains a history of access point configuration change notifications generated by the agent for changes in the access point configuration. The object cgprsAccPtCfgNotifHistMax specifies the maximum number of entries stored in this table. When the table is full, the oldest entries are discarded to make space for new entries.")
_CgprsAccPtCfgNotifHistEntry_Object = MibTableRow
cgprsAccPtCfgNotifHistEntry = _CgprsAccPtCfgNotifHistEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 1, 1)
)
cgprsAccPtCfgNotifHistEntry.setIndexNames(
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifIndex"),
)
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifHistEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifHistEntry.setDescription("A description of a configuration change in the cgprsAccPtTable. A configuration change is said to occur if one of the following happens: - An access point has been created. In this case the object cgprsAccPtCfgNotifAccPtIndex is set to the index of the access point being created and cgprsAccPtCfgNotifReason is set to 'creation'. - An access point has been deleted. In this case the object cgprsAccPtCfgNotifAccPtIndex is set to the index of the access point being deleted and cgprsAccPtCfgNotifReason is set to 'deletion'. - The configuration of an access point has changed. In this case the object cgprsAccPtCfgNotifAccPtIndex is set to the index of the access point being changed and cgprsAccPtCfgNotifReason is set to 'modification'. The configuration change of an access point is said to occur if any of the configurable attributes are changed.")


class _CgprsAccPtCfgNotifIndex_Type(Unsigned32):
    """Custom type cgprsAccPtCfgNotifIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsAccPtCfgNotifIndex_Type.__name__ = "Unsigned32"
_CgprsAccPtCfgNotifIndex_Object = MibTableColumn
cgprsAccPtCfgNotifIndex = _CgprsAccPtCfgNotifIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 1, 1, 1),
    _CgprsAccPtCfgNotifIndex_Type()
)
cgprsAccPtCfgNotifIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifIndex.setDescription("An arbitrary non-zero integer value uniquely identifying each notification previously sent by the GPRS. This value increases monotonically with each notification sent by the Gateway. When it reaches the maximum value, it wraps to 1.")


class _CgprsAccPtCfgNotifAccPtIndex_Type(Unsigned32):
    """Custom type cgprsAccPtCfgNotifAccPtIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgprsAccPtCfgNotifAccPtIndex_Type.__name__ = "Unsigned32"
_CgprsAccPtCfgNotifAccPtIndex_Object = MibTableColumn
cgprsAccPtCfgNotifAccPtIndex = _CgprsAccPtCfgNotifAccPtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 1, 1, 2),
    _CgprsAccPtCfgNotifAccPtIndex_Type()
)
cgprsAccPtCfgNotifAccPtIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifAccPtIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifAccPtIndex.setDescription("This object specifies the access point which has been created, changed or modified.")


class _CgprsAccPtCfgNotifReason_Type(Integer32):
    """Custom type cgprsAccPtCfgNotifReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("modification", 1),
          ("creation", 2),
          ("deletion", 3))
    )


_CgprsAccPtCfgNotifReason_Type.__name__ = "Integer32"
_CgprsAccPtCfgNotifReason_Object = MibTableColumn
cgprsAccPtCfgNotifReason = _CgprsAccPtCfgNotifReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 1, 1, 3),
    _CgprsAccPtCfgNotifReason_Type()
)
cgprsAccPtCfgNotifReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifReason.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifReason.setDescription("This object describes the reason of the notification.")


class _CgprsAccPtCfgNotifEnable_Type(TruthValue):
    """Custom type cgprsAccPtCfgNotifEnable based on TruthValue"""
    defaultValue = 2


_CgprsAccPtCfgNotifEnable_Type.__name__ = "TruthValue"
_CgprsAccPtCfgNotifEnable_Object = MibScalar
cgprsAccPtCfgNotifEnable = _CgprsAccPtCfgNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 2),
    _CgprsAccPtCfgNotifEnable_Type()
)
cgprsAccPtCfgNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifEnable.setDescription("This object controls whether the access point notifications, cgprsAccPtMIBNotifications, are generated. Note that entries in the cgprsAccPtCfgNotifHistTable are generated irrespectively to this object.")


class _CgprsAccPtCfgNotifHistMax_Type(Unsigned32):
    """Custom type cgprsAccPtCfgNotifHistMax based on Unsigned32"""
    defaultValue = 200

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 5000),
    )


_CgprsAccPtCfgNotifHistMax_Type.__name__ = "Unsigned32"
_CgprsAccPtCfgNotifHistMax_Object = MibScalar
cgprsAccPtCfgNotifHistMax = _CgprsAccPtCfgNotifHistMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 3),
    _CgprsAccPtCfgNotifHistMax_Type()
)
cgprsAccPtCfgNotifHistMax.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifHistMax.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifHistMax.setDescription("The maximum size of the event history table, cgprsAccPtCfgNotifHistTable. When the table is full, the oldest entries are removed to make space for new entries.")


class _CgprsAccPtCfgNotifLatestIndex_Type(Unsigned32):
    """Custom type cgprsAccPtCfgNotifLatestIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CgprsAccPtCfgNotifLatestIndex_Type.__name__ = "Unsigned32"
_CgprsAccPtCfgNotifLatestIndex_Object = MibScalar
cgprsAccPtCfgNotifLatestIndex = _CgprsAccPtCfgNotifLatestIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 2, 4),
    _CgprsAccPtCfgNotifLatestIndex_Type()
)
cgprsAccPtCfgNotifLatestIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifLatestIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifLatestIndex.setDescription("The value of cgprsAccPtCfgNotifIndex for the most recently created entry in cgprsAccPtCfgNotifHistTable.")
_CiscoGprsAccPtStatistics_ObjectIdentity = ObjectIdentity
ciscoGprsAccPtStatistics = _CiscoGprsAccPtStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3)
)
_CgprsAccPtStatisticsTable_Object = MibTable
cgprsAccPtStatisticsTable = _CgprsAccPtStatisticsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsTable.setDescription("This table contains the performance statistics of each APN on this Gateway.")
_CgprsAccPtStatisticsEntry_Object = MibTableRow
cgprsAccPtStatisticsEntry = _CgprsAccPtStatisticsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsEntry.setDescription("Entry for each APN in statistics table.")
_CgprsAccPtMsActivatedPdps_Type = Counter32
_CgprsAccPtMsActivatedPdps_Object = MibTableColumn
cgprsAccPtMsActivatedPdps = _CgprsAccPtMsActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 1),
    _CgprsAccPtMsActivatedPdps_Type()
)
cgprsAccPtMsActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtMsActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsActivatedPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.1.")
if mibBuilder.loadTexts:
    cgprsAccPtMsActivatedPdps.setDescription("This object indicates the total number of PDP or Bearer context activation procedures initiated by any MS on this APN. Trigger Condition: This counter is triggered by create PDP or Bearer request message.")
_CgprsAccPtSuccMsActivatedPdps_Type = Counter32
_CgprsAccPtSuccMsActivatedPdps_Object = MibTableColumn
cgprsAccPtSuccMsActivatedPdps = _CgprsAccPtSuccMsActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 2),
    _CgprsAccPtSuccMsActivatedPdps_Type()
)
cgprsAccPtSuccMsActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsActivatedPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.2.")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsActivatedPdps.setDescription("This object indicates the total number of successfully completed PDP or Bearer context activation procedures initiated by MS on this APN. Trigger Condition: This counter is triggered by create PDP or Bearer request message.")
_CgprsAccPtMsActivatedDynPdps_Type = Counter32
_CgprsAccPtMsActivatedDynPdps_Object = MibTableColumn
cgprsAccPtMsActivatedDynPdps = _CgprsAccPtMsActivatedDynPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 3),
    _CgprsAccPtMsActivatedDynPdps_Type()
)
cgprsAccPtMsActivatedDynPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtMsActivatedDynPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsActivatedDynPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.3.")
if mibBuilder.loadTexts:
    cgprsAccPtMsActivatedDynPdps.setDescription("This object indicates the total number of dynamic PDP or Bearer context activation procedures initiated by the MS on this APN. When a MS requests dynamic PDP or Bearer address from the PLMN, a dynamic PDP or Bearer context activation procedure is initiated. Trigger Condition: This counter is triggered by a request message to create a PDP or Bearer context.")
_CgprsAccPtSuccMsActivatedDynPdps_Type = Counter32
_CgprsAccPtSuccMsActivatedDynPdps_Object = MibTableColumn
cgprsAccPtSuccMsActivatedDynPdps = _CgprsAccPtSuccMsActivatedDynPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 4),
    _CgprsAccPtSuccMsActivatedDynPdps_Type()
)
cgprsAccPtSuccMsActivatedDynPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsActivatedDynPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsActivatedDynPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.4.")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsActivatedDynPdps.setDescription("This object indicates the total number of successfully completed dynamic PDP or Bearer context activation procedures initiated by MS on this APN. Trigger Condition: This counter is triggered by a request message to create a PDP or Bearer context.")
_CgprsAccPtMsDeactivatedPdps_Type = Counter32
_CgprsAccPtMsDeactivatedPdps_Object = MibTableColumn
cgprsAccPtMsDeactivatedPdps = _CgprsAccPtMsDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 5),
    _CgprsAccPtMsDeactivatedPdps_Type()
)
cgprsAccPtMsDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtMsDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsDeactivatedPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.5.")
if mibBuilder.loadTexts:
    cgprsAccPtMsDeactivatedPdps.setDescription("This object indicates the total number of PDP or Bearer context deactivation procedures initiated by the MS on this APN. Trigger Condition: This counter is triggered by a request message to delete PDP or Bearer context.")
_CgprsAccPtSuccMsDeactivatedPdps_Type = Counter32
_CgprsAccPtSuccMsDeactivatedPdps_Object = MibTableColumn
cgprsAccPtSuccMsDeactivatedPdps = _CgprsAccPtSuccMsDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 6),
    _CgprsAccPtSuccMsDeactivatedPdps_Type()
)
cgprsAccPtSuccMsDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsDeactivatedPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.6.")
if mibBuilder.loadTexts:
    cgprsAccPtSuccMsDeactivatedPdps.setDescription("This object indicates the total number of successfully completed PDP or Bearer context deactivation procedures initiated by the MS. Trigger Condition: This counter is triggered by a request message to delete PDP or Bearer context.")
_CgprsAccPtNetworkInitPdps_Type = Counter32
_CgprsAccPtNetworkInitPdps_Object = MibTableColumn
cgprsAccPtNetworkInitPdps = _CgprsAccPtNetworkInitPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 7),
    _CgprsAccPtNetworkInitPdps_Type()
)
cgprsAccPtNetworkInitPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkInitPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkInitPdps.setDescription("This object indicates the total number of network initiated PDP or Bearer context activation procedures. Trigger Condition: This counter is triggered by a request message to create PDP or Bearer context.")
_CgprsAccPtSuccNetworkInitPdps_Type = Counter32
_CgprsAccPtSuccNetworkInitPdps_Object = MibTableColumn
cgprsAccPtSuccNetworkInitPdps = _CgprsAccPtSuccNetworkInitPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 8),
    _CgprsAccPtSuccNetworkInitPdps_Type()
)
cgprsAccPtSuccNetworkInitPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitPdps.setDescription("This object indicates the total number of successfully completed network initiated PDP or Bearer context activation procedures. Trigger Condition: This counter is triggered by a request message to create PDP or Bearer context.")
_CgprsAccPtGgsnDeactivatedPdps_Type = Counter32
_CgprsAccPtGgsnDeactivatedPdps_Object = MibTableColumn
cgprsAccPtGgsnDeactivatedPdps = _CgprsAccPtGgsnDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 9),
    _CgprsAccPtGgsnDeactivatedPdps_Type()
)
cgprsAccPtGgsnDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtGgsnDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGgsnDeactivatedPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.7.")
if mibBuilder.loadTexts:
    cgprsAccPtGgsnDeactivatedPdps.setDescription("This object indicates the total number of PDP context deactivation procedures initiated by the Gateway. Trigger Condition: This counter is triggered by delete PDP request message.")
_CgprsAccPtSuccGgsDeactivatedPdps_Type = Counter32
_CgprsAccPtSuccGgsDeactivatedPdps_Object = MibTableColumn
cgprsAccPtSuccGgsDeactivatedPdps = _CgprsAccPtSuccGgsDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 10),
    _CgprsAccPtSuccGgsDeactivatedPdps_Type()
)
cgprsAccPtSuccGgsDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccGgsDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccGgsDeactivatedPdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.8.")
if mibBuilder.loadTexts:
    cgprsAccPtSuccGgsDeactivatedPdps.setDescription("This object indicates the total number of successfully completed PDP context deactivation procedures initiated by the Gateway. Trigger Condition: This counter is triggered by delete PDP request message.")
_CgprsAccPtActivePdps_Type = Gauge32
_CgprsAccPtActivePdps_Object = MibTableColumn
cgprsAccPtActivePdps = _CgprsAccPtActivePdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 11),
    _CgprsAccPtActivePdps_Type()
)
cgprsAccPtActivePdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtActivePdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtActivePdps.setReference("GSM 12.04: Digital cellular telecommunications system (Phase 2+); Performance data measurements, Section: B.9.1.9.")
if mibBuilder.loadTexts:
    cgprsAccPtActivePdps.setDescription("This object indicates the current number of active PDP or Bearer contexts on this APN. Trigger Condition: This counter is incremented/ decremented by a request message to create/delete PDP or Bearer context respectively.")
_CgprsAccPtUpstreamTrafficVol_Type = Counter32
_CgprsAccPtUpstreamTrafficVol_Object = MibTableColumn
cgprsAccPtUpstreamTrafficVol = _CgprsAccPtUpstreamTrafficVol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 12),
    _CgprsAccPtUpstreamTrafficVol_Type()
)
cgprsAccPtUpstreamTrafficVol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtUpstreamTrafficVol.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtUpstreamTrafficVol.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtUpstreamTrafficVol.setDescription("This object indicates the total payload volume in upstream traffic. Data flow from MS to PDN is considered to be upstream traffic. This object is deprecated by cgprsAccPtRevUpstreamTrafficVol.")
_CgprsAccPtDownstreamTrafficVol_Type = Counter32
_CgprsAccPtDownstreamTrafficVol_Object = MibTableColumn
cgprsAccPtDownstreamTrafficVol = _CgprsAccPtDownstreamTrafficVol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 13),
    _CgprsAccPtDownstreamTrafficVol_Type()
)
cgprsAccPtDownstreamTrafficVol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDownstreamTrafficVol.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtDownstreamTrafficVol.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtDownstreamTrafficVol.setDescription("This object indicates the total payload volume in downstream traffic. Data flow from PDN to MS is considered as downstream traffic. This object is deprecated by cgprsAccPtRevDownstrTrafficVol.")
_CgprsAccPtSourceAddrViolTpdus_Type = Counter32
_CgprsAccPtSourceAddrViolTpdus_Object = MibTableColumn
cgprsAccPtSourceAddrViolTpdus = _CgprsAccPtSourceAddrViolTpdus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 14),
    _CgprsAccPtSourceAddrViolTpdus_Type()
)
cgprsAccPtSourceAddrViolTpdus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSourceAddrViolTpdus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSourceAddrViolTpdus.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtSourceAddrViolTpdus.setDescription("This object indicates the total number of upstream TPDU's that have been dropped due to source address violation as specified by cgprsAccPtVerifyUpStrTpduSrcAddr.")
_CgprsAccPtDestAddrViolTpdus_Type = Counter32
_CgprsAccPtDestAddrViolTpdus_Object = MibTableColumn
cgprsAccPtDestAddrViolTpdus = _CgprsAccPtDestAddrViolTpdus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 15),
    _CgprsAccPtDestAddrViolTpdus_Type()
)
cgprsAccPtDestAddrViolTpdus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDestAddrViolTpdus.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDestAddrViolTpdus.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtDestAddrViolTpdus.setDescription("This object indicates the total number of upstream TPDU's that have been dropped due to destination address violation as specified by cgprsAccPtVerifyUpStrTpduDstAddr.")
_CgprsAccPtRedirInterMobilTraffic_Type = Counter32
_CgprsAccPtRedirInterMobilTraffic_Object = MibTableColumn
cgprsAccPtRedirInterMobilTraffic = _CgprsAccPtRedirInterMobilTraffic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 16),
    _CgprsAccPtRedirInterMobilTraffic_Type()
)
cgprsAccPtRedirInterMobilTraffic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilTraffic.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilTraffic.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtRedirInterMobilTraffic.setDescription("This object represents the total number of packets, pertaining to inter mobile communication, that have been redirected to device specified by cgprsAccPtRedirInterMobilAddr.")
_CgprsAccPtRevUpstreamTrafficVol_Type = Counter64
_CgprsAccPtRevUpstreamTrafficVol_Object = MibTableColumn
cgprsAccPtRevUpstreamTrafficVol = _CgprsAccPtRevUpstreamTrafficVol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 17),
    _CgprsAccPtRevUpstreamTrafficVol_Type()
)
cgprsAccPtRevUpstreamTrafficVol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtRevUpstreamTrafficVol.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRevUpstreamTrafficVol.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtRevUpstreamTrafficVol.setDescription("This object indicates the total payload volume in upstream traffic. Data flow from MS to PDN is considered to be upstream traffic. Trigger Condition: This counter is triggered when upstream traffic is being routed to PDN.")
_CgprsAccPtRevDownstrTrafficVol_Type = Counter64
_CgprsAccPtRevDownstrTrafficVol_Object = MibTableColumn
cgprsAccPtRevDownstrTrafficVol = _CgprsAccPtRevDownstrTrafficVol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 18),
    _CgprsAccPtRevDownstrTrafficVol_Type()
)
cgprsAccPtRevDownstrTrafficVol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtRevDownstrTrafficVol.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRevDownstrTrafficVol.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtRevDownstrTrafficVol.setDescription("This object indicates the total payload volume in downstream traffic. Data flow from PDN to MS is considered as downstream traffic. Trigger Condition: This counter is triggered when downstream traffic is being routed to PDN.")
_CgprsAccPtUpstreamPacketCount_Type = Counter32
_CgprsAccPtUpstreamPacketCount_Object = MibTableColumn
cgprsAccPtUpstreamPacketCount = _CgprsAccPtUpstreamPacketCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 19),
    _CgprsAccPtUpstreamPacketCount_Type()
)
cgprsAccPtUpstreamPacketCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtUpstreamPacketCount.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtUpstreamPacketCount.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtUpstreamPacketCount.setDescription("This object represents the total number of upstream packets sent on this APN. Data flow from MS to PDN is considered to be upstream traffic. Trigger Condition: This counter is triggered when upstream traffic is being routed to PDN.")
_CgprsAccPtDownstreamPacketCount_Type = Counter32
_CgprsAccPtDownstreamPacketCount_Object = MibTableColumn
cgprsAccPtDownstreamPacketCount = _CgprsAccPtDownstreamPacketCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 20),
    _CgprsAccPtDownstreamPacketCount_Type()
)
cgprsAccPtDownstreamPacketCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDownstreamPacketCount.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDownstreamPacketCount.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtDownstreamPacketCount.setDescription("This object represents the total number of downstream packets sent on this APN. Data flow from PDN to MS is considered to be downstream traffic. Trigger Condition: This counter is triggered when downstream traffic is being routed to PDN.")
_CgprsAccPtDhcpAddrRequests_Type = Counter32
_CgprsAccPtDhcpAddrRequests_Object = MibTableColumn
cgprsAccPtDhcpAddrRequests = _CgprsAccPtDhcpAddrRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 21),
    _CgprsAccPtDhcpAddrRequests_Type()
)
cgprsAccPtDhcpAddrRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrRequests.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrRequests.setDescription("This object represents the total number of DHCP address request sent by the Gateway on this APN. Trigger Condition: This counter is triggered by create PDP or Bearer request message.")
_CgprsAccPtSuccDhcpAddrRequests_Type = Counter32
_CgprsAccPtSuccDhcpAddrRequests_Object = MibTableColumn
cgprsAccPtSuccDhcpAddrRequests = _CgprsAccPtSuccDhcpAddrRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 22),
    _CgprsAccPtSuccDhcpAddrRequests_Type()
)
cgprsAccPtSuccDhcpAddrRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccDhcpAddrRequests.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccDhcpAddrRequests.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtSuccDhcpAddrRequests.setDescription("This object represents the total number of successful DHCP address request sent by the Gateway on this APN. Trigger Condition: This counter is triggered by create PDP or Bearer request message.")
_CgprsAccPtDhcpAddrReleases_Type = Counter32
_CgprsAccPtDhcpAddrReleases_Object = MibTableColumn
cgprsAccPtDhcpAddrReleases = _CgprsAccPtDhcpAddrReleases_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 23),
    _CgprsAccPtDhcpAddrReleases_Type()
)
cgprsAccPtDhcpAddrReleases.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrReleases.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrReleases.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpAddrReleases.setDescription("This object represents the total number of DHCP address release request sent by the Gateway on this APN. Trigger Condition: This counter is triggered by delete PDP or Bearer request message.")
_CgprsAccPtIpv6MsActivatedPdps_Type = Counter32
_CgprsAccPtIpv6MsActivatedPdps_Object = MibTableColumn
cgprsAccPtIpv6MsActivatedPdps = _CgprsAccPtIpv6MsActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 24),
    _CgprsAccPtIpv6MsActivatedPdps_Type()
)
cgprsAccPtIpv6MsActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsActivatedPdps.setDescription("This object indicates the total number of IPv6 PDP or Bearer context activation procedures initiated by any MS on this APN. Trigger Condition: This counter is triggered by a request message to create PDP or Bearer context.")
_CgprsAccPtIpv6MsSuccActivatedPdps_Type = Counter32
_CgprsAccPtIpv6MsSuccActivatedPdps_Object = MibTableColumn
cgprsAccPtIpv6MsSuccActivatedPdps = _CgprsAccPtIpv6MsSuccActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 25),
    _CgprsAccPtIpv6MsSuccActivatedPdps_Type()
)
cgprsAccPtIpv6MsSuccActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsSuccActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsSuccActivatedPdps.setDescription("This object indicates the total number of successfully completed IPv6 PDP or Bearer context activation procedures initiated by MS on this APN. Trigger Condition: This counter is triggered by create PDP or Bearer response message sent by the Gateway.")
_CgprsAccPtIpv6NetworkInitDeactPdps_Type = Counter32
_CgprsAccPtIpv6NetworkInitDeactPdps_Object = MibTableColumn
cgprsAccPtIpv6NetworkInitDeactPdps = _CgprsAccPtIpv6NetworkInitDeactPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 26),
    _CgprsAccPtIpv6NetworkInitDeactPdps_Type()
)
cgprsAccPtIpv6NetworkInitDeactPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6NetworkInitDeactPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6NetworkInitDeactPdps.setDescription("This object indicates the total number of IPv6 PDP or Bearer context deactivation procedures initiated by network. Trigger Condition: This counter is triggered by delete PDP or Bearer request message by network.")
_CgprsAccPtIpv6NetworkInitDeactSuccPdps_Type = Counter32
_CgprsAccPtIpv6NetworkInitDeactSuccPdps_Object = MibTableColumn
cgprsAccPtIpv6NetworkInitDeactSuccPdps = _CgprsAccPtIpv6NetworkInitDeactSuccPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 27),
    _CgprsAccPtIpv6NetworkInitDeactSuccPdps_Type()
)
cgprsAccPtIpv6NetworkInitDeactSuccPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6NetworkInitDeactSuccPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6NetworkInitDeactSuccPdps.setDescription("This object indicates the total number of successfully completed IPv6 PDP or Bearer context deactivation procedures initiated by the network on this APN. Trigger Condition: This counter is triggered by delete PDP or Bearer response message by network.")
_CgprsAccPtIpv6MsActivatedDynPdps_Type = Counter32
_CgprsAccPtIpv6MsActivatedDynPdps_Object = MibTableColumn
cgprsAccPtIpv6MsActivatedDynPdps = _CgprsAccPtIpv6MsActivatedDynPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 28),
    _CgprsAccPtIpv6MsActivatedDynPdps_Type()
)
cgprsAccPtIpv6MsActivatedDynPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsActivatedDynPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsActivatedDynPdps.setDescription("This object indicates the total number of dynamic IPv6 PDP or Bearer context activation procedures initiated by the MS on this APN. When a MS requests dynamic PDP or Bearer address from the PLMN, a dynamic PDP or Bearer context activation procedure is initiated. Trigger Condition: This counter is triggered by create PDP or Bearer request message, received by Gateway from an MS.")
_CgprsAccPtIpv6MsSuccActivatedDynPdps_Type = Counter32
_CgprsAccPtIpv6MsSuccActivatedDynPdps_Object = MibTableColumn
cgprsAccPtIpv6MsSuccActivatedDynPdps = _CgprsAccPtIpv6MsSuccActivatedDynPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 29),
    _CgprsAccPtIpv6MsSuccActivatedDynPdps_Type()
)
cgprsAccPtIpv6MsSuccActivatedDynPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsSuccActivatedDynPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsSuccActivatedDynPdps.setDescription("This object indicates the total number of successfully completed dynamic IPv6 PDP or Bearer context activation procedures initiated by MS on this APN. Trigger Condition: This counter is triggered by create PDP or Bearer response message.")
_CgprsAccPtIpv6MsDeactivatedPdps_Type = Counter32
_CgprsAccPtIpv6MsDeactivatedPdps_Object = MibTableColumn
cgprsAccPtIpv6MsDeactivatedPdps = _CgprsAccPtIpv6MsDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 30),
    _CgprsAccPtIpv6MsDeactivatedPdps_Type()
)
cgprsAccPtIpv6MsDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsDeactivatedPdps.setDescription("This object indicates the total number of IPv6 PDP or Bearer context deactivation procedures initiated by the MS on this APN. Trigger Condition: This counter is triggered by delete PDP or Bearer request message.")
_CgprsAccPtIpv6MsSuccDeactivatedPdps_Type = Counter32
_CgprsAccPtIpv6MsSuccDeactivatedPdps_Object = MibTableColumn
cgprsAccPtIpv6MsSuccDeactivatedPdps = _CgprsAccPtIpv6MsSuccDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 31),
    _CgprsAccPtIpv6MsSuccDeactivatedPdps_Type()
)
cgprsAccPtIpv6MsSuccDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsSuccDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6MsSuccDeactivatedPdps.setDescription("This object indicates the total number of successfully completed IPv6 PDP or Bearer context deactivation procedures initiated by the MS on this APN. Trigger Condition: This counter is triggered by delete PDP or Bearer context response message.")
_CgprsAccPtIpv6GgsnDeactivatedPdps_Type = Counter32
_CgprsAccPtIpv6GgsnDeactivatedPdps_Object = MibTableColumn
cgprsAccPtIpv6GgsnDeactivatedPdps = _CgprsAccPtIpv6GgsnDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 32),
    _CgprsAccPtIpv6GgsnDeactivatedPdps_Type()
)
cgprsAccPtIpv6GgsnDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6GgsnDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6GgsnDeactivatedPdps.setDescription("This object indicates the total number of IPv6 PDP context deactivation procedures initiated by the Gateway on this APN. Trigger Condition: This counter is triggered by delete PDP request message, sent by the Gateway to a MME or SGSN.")
_CgprsAccPtIpv6GgsnSuccDeactivatedPdps_Type = Counter32
_CgprsAccPtIpv6GgsnSuccDeactivatedPdps_Object = MibTableColumn
cgprsAccPtIpv6GgsnSuccDeactivatedPdps = _CgprsAccPtIpv6GgsnSuccDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 33),
    _CgprsAccPtIpv6GgsnSuccDeactivatedPdps_Type()
)
cgprsAccPtIpv6GgsnSuccDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6GgsnSuccDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6GgsnSuccDeactivatedPdps.setDescription("This object indicates the total number of successfully completed IPv6 PDP context deactivation procedures initiated by the Gateway on this APN. Trigger Condition: This counter is triggered by delete PDP response message, received by the Gateway from a MME or SGSN.")
_CgprsAccPtIpv6UpstreamTrafficVolume_Type = Counter64
_CgprsAccPtIpv6UpstreamTrafficVolume_Object = MibTableColumn
cgprsAccPtIpv6UpstreamTrafficVolume = _CgprsAccPtIpv6UpstreamTrafficVolume_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 34),
    _CgprsAccPtIpv6UpstreamTrafficVolume_Type()
)
cgprsAccPtIpv6UpstreamTrafficVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6UpstreamTrafficVolume.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6UpstreamTrafficVolume.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6UpstreamTrafficVolume.setDescription("This object indicates the total payload volume in upstream traffic sent on this APN. Data flow from MS to PDN is considered to be upstream traffic. Trigger Condition: This counter is triggered when upstream traffic is being routed to PDN.")
_CgprsAccPtIpv6DownstreamTrafficVolume_Type = Counter64
_CgprsAccPtIpv6DownstreamTrafficVolume_Object = MibTableColumn
cgprsAccPtIpv6DownstreamTrafficVolume = _CgprsAccPtIpv6DownstreamTrafficVolume_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 35),
    _CgprsAccPtIpv6DownstreamTrafficVolume_Type()
)
cgprsAccPtIpv6DownstreamTrafficVolume.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DownstreamTrafficVolume.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DownstreamTrafficVolume.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DownstreamTrafficVolume.setDescription("This object indicates the total payload volume in downstream traffic sent on this APN. Data flow from PDN to MS is considered as downstream traffic. Trigger Condition: This counter is triggered when downstream traffic is being routed to PDN.")
_CgprsAccPtIpv6UpstreamPackets_Type = Counter32
_CgprsAccPtIpv6UpstreamPackets_Object = MibTableColumn
cgprsAccPtIpv6UpstreamPackets = _CgprsAccPtIpv6UpstreamPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 36),
    _CgprsAccPtIpv6UpstreamPackets_Type()
)
cgprsAccPtIpv6UpstreamPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6UpstreamPackets.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6UpstreamPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6UpstreamPackets.setDescription("This object indicates the total number of upstream packets sent on this APN. Data flow from MS to PDN is considered to be upstream traffic. Trigger Condition: This counter is triggered when upstream traffic is being routed to PDN.")
_CgprsAccPtIpv6DownstreamPackets_Type = Counter32
_CgprsAccPtIpv6DownstreamPackets_Object = MibTableColumn
cgprsAccPtIpv6DownstreamPackets = _CgprsAccPtIpv6DownstreamPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 37),
    _CgprsAccPtIpv6DownstreamPackets_Type()
)
cgprsAccPtIpv6DownstreamPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DownstreamPackets.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DownstreamPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6DownstreamPackets.setDescription("This object represents the total number of downstream packets sent on this APN. Data flow from PDN to MS is considered to be downstream traffic. Trigger Condition: This counter is triggered when downstream traffic is being routed to PDN.")
_CgprsAccPtPdpUpdateReqSent_Type = Counter32
_CgprsAccPtPdpUpdateReqSent_Object = MibTableColumn
cgprsAccPtPdpUpdateReqSent = _CgprsAccPtPdpUpdateReqSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 38),
    _CgprsAccPtPdpUpdateReqSent_Type()
)
cgprsAccPtPdpUpdateReqSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtPdpUpdateReqSent.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPdpUpdateReqSent.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsAccPtPdpUpdateReqSent.setDescription("This object represents the total number of PDP or Bearer context update requests sent on this APN. Trigger Condition: This counter is triggered when a PDP or Bearer context update request is initiated.")
_CgprsAccPtSuccPdpUpdateResRcvd_Type = Counter32
_CgprsAccPtSuccPdpUpdateResRcvd_Object = MibTableColumn
cgprsAccPtSuccPdpUpdateResRcvd = _CgprsAccPtSuccPdpUpdateResRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 39),
    _CgprsAccPtSuccPdpUpdateResRcvd_Type()
)
cgprsAccPtSuccPdpUpdateResRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccPdpUpdateResRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccPdpUpdateResRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsAccPtSuccPdpUpdateResRcvd.setDescription("This object represents the total number of successful PDP or Bearer context update responses received with a cause value 'Request accepted' for the initiated update requests on this APN. Trigger condition: This counter is triggered when a update response with cause value 'Request accepted' is received on this APN.")
_CgprsAccPtCoaRcvd_Type = Counter32
_CgprsAccPtCoaRcvd_Object = MibTableColumn
cgprsAccPtCoaRcvd = _CgprsAccPtCoaRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 40),
    _CgprsAccPtCoaRcvd_Type()
)
cgprsAccPtCoaRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtCoaRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCoaRcvd.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsAccPtCoaRcvd.setDescription("This object represents the total number of Change of Authorization (COA) messages received on this APN. Trigger condition: This counter is triggered when a COA message is received.")
_CgprsAccPtCoaSuccess_Type = Counter32
_CgprsAccPtCoaSuccess_Object = MibTableColumn
cgprsAccPtCoaSuccess = _CgprsAccPtCoaSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 41),
    _CgprsAccPtCoaSuccess_Type()
)
cgprsAccPtCoaSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtCoaSuccess.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCoaSuccess.setUnits("messages")
if mibBuilder.loadTexts:
    cgprsAccPtCoaSuccess.setDescription("This object represents the number of COA messages that were acknowledged by the Gateway with a COA ACK. Trigger condition: This counter is triggered when a COA ACK is sent by the Gateway.")
_CgprsAccPtDtEnabled_Type = Counter32
_CgprsAccPtDtEnabled_Object = MibTableColumn
cgprsAccPtDtEnabled = _CgprsAccPtDtEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 42),
    _CgprsAccPtDtEnabled_Type()
)
cgprsAccPtDtEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDtEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDtEnabled.setUnits("pdps")
if mibBuilder.loadTexts:
    cgprsAccPtDtEnabled.setDescription("This object represents the number of times Direct tunnel is enabled for the PDP contexts on this APN in Gateway.")
_CgprsAccPtTotalBearers_Type = Counter32
_CgprsAccPtTotalBearers_Object = MibTableColumn
cgprsAccPtTotalBearers = _CgprsAccPtTotalBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 43),
    _CgprsAccPtTotalBearers_Type()
)
cgprsAccPtTotalBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtTotalBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTotalBearers.setDescription("This object indicates the total number of Bearers in this APN.")
_CgprsAccPtTotRmtInitCreateBearers_Type = Counter32
_CgprsAccPtTotRmtInitCreateBearers_Object = MibTableColumn
cgprsAccPtTotRmtInitCreateBearers = _CgprsAccPtTotRmtInitCreateBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 44),
    _CgprsAccPtTotRmtInitCreateBearers_Type()
)
cgprsAccPtTotRmtInitCreateBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtTotRmtInitCreateBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTotRmtInitCreateBearers.setDescription("This object indicates the total number of Bearer creation initiated by MME, SGSN or MS.")
_CgprsAccPtSuccRmtInitCreateBearers_Type = Counter32
_CgprsAccPtSuccRmtInitCreateBearers_Object = MibTableColumn
cgprsAccPtSuccRmtInitCreateBearers = _CgprsAccPtSuccRmtInitCreateBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 45),
    _CgprsAccPtSuccRmtInitCreateBearers_Type()
)
cgprsAccPtSuccRmtInitCreateBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccRmtInitCreateBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccRmtInitCreateBearers.setDescription("This object indicates the total number of successful Bearer creation initiated by MME, SGSN or MS.")
_CgprsAccPtNetworkInitDeleteBearers_Type = Counter32
_CgprsAccPtNetworkInitDeleteBearers_Object = MibTableColumn
cgprsAccPtNetworkInitDeleteBearers = _CgprsAccPtNetworkInitDeleteBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 46),
    _CgprsAccPtNetworkInitDeleteBearers_Type()
)
cgprsAccPtNetworkInitDeleteBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkInitDeleteBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtNetworkInitDeleteBearers.setDescription("This object indicates the total number of Bearer delete initiated by network.")
_CgprsAccPtTotRmtInitModifyBearers_Type = Counter32
_CgprsAccPtTotRmtInitModifyBearers_Object = MibTableColumn
cgprsAccPtTotRmtInitModifyBearers = _CgprsAccPtTotRmtInitModifyBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 47),
    _CgprsAccPtTotRmtInitModifyBearers_Type()
)
cgprsAccPtTotRmtInitModifyBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtTotRmtInitModifyBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTotRmtInitModifyBearers.setDescription("This object indicates the total number of Bearer modify initiated by MME or SGSN.")
_CgprsAccPtSuccRmtInitModifyBearers_Type = Counter32
_CgprsAccPtSuccRmtInitModifyBearers_Object = MibTableColumn
cgprsAccPtSuccRmtInitModifyBearers = _CgprsAccPtSuccRmtInitModifyBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 48),
    _CgprsAccPtSuccRmtInitModifyBearers_Type()
)
cgprsAccPtSuccRmtInitModifyBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccRmtInitModifyBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccRmtInitModifyBearers.setDescription("This object indicates the total number of successful Bearer modify initiated by MME or SGSN.")
_CgprsAccPtTotNetworkInitUpdateBearers_Type = Counter32
_CgprsAccPtTotNetworkInitUpdateBearers_Object = MibTableColumn
cgprsAccPtTotNetworkInitUpdateBearers = _CgprsAccPtTotNetworkInitUpdateBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 49),
    _CgprsAccPtTotNetworkInitUpdateBearers_Type()
)
cgprsAccPtTotNetworkInitUpdateBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtTotNetworkInitUpdateBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTotNetworkInitUpdateBearers.setDescription("This object indicates the total number of Bearer update initiated by network.")
_CgprsAccPtSuccNetworkInitUpdateBearers_Type = Counter32
_CgprsAccPtSuccNetworkInitUpdateBearers_Object = MibTableColumn
cgprsAccPtSuccNetworkInitUpdateBearers = _CgprsAccPtSuccNetworkInitUpdateBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 50),
    _CgprsAccPtSuccNetworkInitUpdateBearers_Type()
)
cgprsAccPtSuccNetworkInitUpdateBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitUpdateBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitUpdateBearers.setDescription("This object indicates the total number of successful Bearer update initiated by network.")
_CgprsAccPtTotNetworkInitCreateDedBearers_Type = Counter32
_CgprsAccPtTotNetworkInitCreateDedBearers_Object = MibTableColumn
cgprsAccPtTotNetworkInitCreateDedBearers = _CgprsAccPtTotNetworkInitCreateDedBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 51),
    _CgprsAccPtTotNetworkInitCreateDedBearers_Type()
)
cgprsAccPtTotNetworkInitCreateDedBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtTotNetworkInitCreateDedBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTotNetworkInitCreateDedBearers.setDescription("This object indicates the total number of dedicated Bearer creation initiated by network.")
_CgprsAccPtSuccNetworkInitCreateDedBearers_Type = Counter32
_CgprsAccPtSuccNetworkInitCreateDedBearers_Object = MibTableColumn
cgprsAccPtSuccNetworkInitCreateDedBearers = _CgprsAccPtSuccNetworkInitCreateDedBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 52),
    _CgprsAccPtSuccNetworkInitCreateDedBearers_Type()
)
cgprsAccPtSuccNetworkInitCreateDedBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitCreateDedBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitCreateDedBearers.setDescription("This object indicates the total number of successful dedicated Bearer creation initiated by network.")
_CgprsAccPtTotNetworkInitCreateIPv6DedBearers_Type = Counter32
_CgprsAccPtTotNetworkInitCreateIPv6DedBearers_Object = MibTableColumn
cgprsAccPtTotNetworkInitCreateIPv6DedBearers = _CgprsAccPtTotNetworkInitCreateIPv6DedBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 53),
    _CgprsAccPtTotNetworkInitCreateIPv6DedBearers_Type()
)
cgprsAccPtTotNetworkInitCreateIPv6DedBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtTotNetworkInitCreateIPv6DedBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtTotNetworkInitCreateIPv6DedBearers.setDescription("This object indicates the total number of IPv6 dedicated Bearer creation initiated by network.")
_CgprsAccPtSuccNetworkInitCreateIPv6DedBearers_Type = Counter32
_CgprsAccPtSuccNetworkInitCreateIPv6DedBearers_Object = MibTableColumn
cgprsAccPtSuccNetworkInitCreateIPv6DedBearers = _CgprsAccPtSuccNetworkInitCreateIPv6DedBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 54),
    _CgprsAccPtSuccNetworkInitCreateIPv6DedBearers_Type()
)
cgprsAccPtSuccNetworkInitCreateIPv6DedBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitCreateIPv6DedBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtSuccNetworkInitCreateIPv6DedBearers.setDescription("This object indicates the total number of IPv6 dedicated Bearer creation initiated by network.")
_CgprsAccPtv4v6MsActivatedPdps_Type = Counter32
_CgprsAccPtv4v6MsActivatedPdps_Object = MibTableColumn
cgprsAccPtv4v6MsActivatedPdps = _CgprsAccPtv4v6MsActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 55),
    _CgprsAccPtv4v6MsActivatedPdps_Type()
)
cgprsAccPtv4v6MsActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6MsActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6MsActivatedPdps.setDescription("This object indicates the total number of IPv4v6 PDP or Bearer context activation procedures initiated by any MS on this APN.")
_CgprsAccPtv4v6SuccMsActivatedPdps_Type = Counter32
_CgprsAccPtv4v6SuccMsActivatedPdps_Object = MibTableColumn
cgprsAccPtv4v6SuccMsActivatedPdps = _CgprsAccPtv4v6SuccMsActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 56),
    _CgprsAccPtv4v6SuccMsActivatedPdps_Type()
)
cgprsAccPtv4v6SuccMsActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6SuccMsActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6SuccMsActivatedPdps.setDescription("This object indicates the total number of successfully completed IPv4v6 PDP or Bearer context activation procedures initiated by MS on this APN.")
_CgprsAccPtv4v6MsDeactivatedPdps_Type = Counter32
_CgprsAccPtv4v6MsDeactivatedPdps_Object = MibTableColumn
cgprsAccPtv4v6MsDeactivatedPdps = _CgprsAccPtv4v6MsDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 57),
    _CgprsAccPtv4v6MsDeactivatedPdps_Type()
)
cgprsAccPtv4v6MsDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6MsDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6MsDeactivatedPdps.setDescription("This object indicates the total number of IPv4v6 PDP or Bearer context deactivation procedures initiated by the MS on this APN.")
_CgprsAccPtv4v6SuccMsDeactivatedPdps_Type = Counter32
_CgprsAccPtv4v6SuccMsDeactivatedPdps_Object = MibTableColumn
cgprsAccPtv4v6SuccMsDeactivatedPdps = _CgprsAccPtv4v6SuccMsDeactivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 58),
    _CgprsAccPtv4v6SuccMsDeactivatedPdps_Type()
)
cgprsAccPtv4v6SuccMsDeactivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6SuccMsDeactivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6SuccMsDeactivatedPdps.setDescription("This object indicates the total number of successfully completed IPv4v6 PDP or Bearer context deactivation procedures initiated by the MS on this APN.")
_CgprsAccPtv4v6ActDedbearerPdps_Type = Counter32
_CgprsAccPtv4v6ActDedbearerPdps_Object = MibTableColumn
cgprsAccPtv4v6ActDedbearerPdps = _CgprsAccPtv4v6ActDedbearerPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 59),
    _CgprsAccPtv4v6ActDedbearerPdps_Type()
)
cgprsAccPtv4v6ActDedbearerPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6ActDedbearerPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6ActDedbearerPdps.setDescription("This object indicates the total number of IPv4v6, dedicated Bearer activations that were initiated by the PGW on this APN.")
_CgprsAccPtv4v6SuccActDedbearerPdps_Type = Counter32
_CgprsAccPtv4v6SuccActDedbearerPdps_Object = MibTableColumn
cgprsAccPtv4v6SuccActDedbearerPdps = _CgprsAccPtv4v6SuccActDedbearerPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 60),
    _CgprsAccPtv4v6SuccActDedbearerPdps_Type()
)
cgprsAccPtv4v6SuccActDedbearerPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6SuccActDedbearerPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtv4v6SuccActDedbearerPdps.setDescription("This object indicates the total number of IPv4v6 dedicated Bearers that were successfully activated by the PGW.")
_CgprsAccPtDhcpProxServDiscover_Type = Counter32
_CgprsAccPtDhcpProxServDiscover_Object = MibTableColumn
cgprsAccPtDhcpProxServDiscover = _CgprsAccPtDhcpProxServDiscover_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 61),
    _CgprsAccPtDhcpProxServDiscover_Type()
)
cgprsAccPtDhcpProxServDiscover.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServDiscover.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServDiscover.setDescription("This object represents the number of DHCP Discover messages received by the Gateway. The UE sends this message upon bootup/lease rebinding timer expiry.")
_CgprsAccPtDhcpProxServRequest_Type = Counter32
_CgprsAccPtDhcpProxServRequest_Object = MibTableColumn
cgprsAccPtDhcpProxServRequest = _CgprsAccPtDhcpProxServRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 62),
    _CgprsAccPtDhcpProxServRequest_Type()
)
cgprsAccPtDhcpProxServRequest.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServRequest.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServRequest.setDescription("This object represents the number of DHCP request messages received by the Gateway. The UE may send the DHCP-Request message with Requested-IP-Address option in one of the many following scenarios: UE is rebooting and it has an IPv4-address with unexpired lease. UE is selecting an offer from the DHCP-server. UE is renewing the lease. UE is attempting to rebind the lease.")
_CgprsAccPtDhcpProxServDeclines_Type = Counter32
_CgprsAccPtDhcpProxServDeclines_Object = MibTableColumn
cgprsAccPtDhcpProxServDeclines = _CgprsAccPtDhcpProxServDeclines_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 63),
    _CgprsAccPtDhcpProxServDeclines_Type()
)
cgprsAccPtDhcpProxServDeclines.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServDeclines.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServDeclines.setDescription("This object represents the number of DHCP decline messages received by the Gateway from UE. The UE may send this message when the IP-address it received is found to be already in use by another device.")
_CgprsAccPtDhcpProxServRelease_Type = Counter32
_CgprsAccPtDhcpProxServRelease_Object = MibTableColumn
cgprsAccPtDhcpProxServRelease = _CgprsAccPtDhcpProxServRelease_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 64),
    _CgprsAccPtDhcpProxServRelease_Type()
)
cgprsAccPtDhcpProxServRelease.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServRelease.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServRelease.setDescription("This object represents the number DHCP - Release messages received by the Gateway. The User Equipment may send this message when the IPv4-session is terminated.")
_CgprsAccPtDhcpProxServOffer_Type = Counter32
_CgprsAccPtDhcpProxServOffer_Object = MibTableColumn
cgprsAccPtDhcpProxServOffer = _CgprsAccPtDhcpProxServOffer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 65),
    _CgprsAccPtDhcpProxServOffer_Type()
)
cgprsAccPtDhcpProxServOffer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServOffer.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServOffer.setDescription("This object represents the number of DHCP offer messages sent by the Gateway. The Gateway sends this message on allocating a Requested IP address to the User equipment.")
_CgprsAccPtDhcpProxServAcks_Type = Counter32
_CgprsAccPtDhcpProxServAcks_Object = MibTableColumn
cgprsAccPtDhcpProxServAcks = _CgprsAccPtDhcpProxServAcks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 66),
    _CgprsAccPtDhcpProxServAcks_Type()
)
cgprsAccPtDhcpProxServAcks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServAcks.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServAcks.setDescription("This object represents the number of DHCP Acknowledge messages sent by the Gateway. The Gateway sends this message to the User equipment in response to a DHCP-Request message.")
_CgprsAccPtDhcpProxServNaks_Type = Counter32
_CgprsAccPtDhcpProxServNaks_Object = MibTableColumn
cgprsAccPtDhcpProxServNaks = _CgprsAccPtDhcpProxServNaks_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 67),
    _CgprsAccPtDhcpProxServNaks_Type()
)
cgprsAccPtDhcpProxServNaks.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServNaks.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServNaks.setDescription("This object represents the number of DHCP-Negative-Acknowledge messages sent by the Gateway. The Gateway sends DHCP-Negative acknowledge message to the User Equipment in the following cases: If the DHCP-Request contains an IP-address that is different from the address that PGW sent in the DHCP-Offer. If PGW is unable to allocate the offered IP-address")
_CgprsAccPtDhcpProxServInform_Type = Counter32
_CgprsAccPtDhcpProxServInform_Object = MibTableColumn
cgprsAccPtDhcpProxServInform = _CgprsAccPtDhcpProxServInform_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 68),
    _CgprsAccPtDhcpProxServInform_Type()
)
cgprsAccPtDhcpProxServInform.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServInform.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServInform.setDescription("This object represents the number of DHCP-Inform message sent by the Gateway. The Gateway shall respond with a DHCP-Acknowledge to the DHCP-Inform message sent by the UE")
_CgprsAccPtDhcpProxServUnknowMsg_Type = Counter32
_CgprsAccPtDhcpProxServUnknowMsg_Object = MibTableColumn
cgprsAccPtDhcpProxServUnknowMsg = _CgprsAccPtDhcpProxServUnknowMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 69),
    _CgprsAccPtDhcpProxServUnknowMsg_Type()
)
cgprsAccPtDhcpProxServUnknowMsg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServUnknowMsg.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServUnknowMsg.setDescription("This object represents the number of DHCP-Unknown messages received by the Gateway. DHCP-Control messages, with unknown format are specified as DHCP-uknown message.")
_CgprsAccPtDhcpProxServRetryDrops_Type = Counter32
_CgprsAccPtDhcpProxServRetryDrops_Object = MibTableColumn
cgprsAccPtDhcpProxServRetryDrops = _CgprsAccPtDhcpProxServRetryDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 70),
    _CgprsAccPtDhcpProxServRetryDrops_Type()
)
cgprsAccPtDhcpProxServRetryDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServRetryDrops.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServRetryDrops.setDescription("This object represents the number of times the Gateway has retried to establish a connection with the Proxy server.")
_CgprsAccPtDhcpProxServErrDrops_Type = Counter32
_CgprsAccPtDhcpProxServErrDrops_Object = MibTableColumn
cgprsAccPtDhcpProxServErrDrops = _CgprsAccPtDhcpProxServErrDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 71),
    _CgprsAccPtDhcpProxServErrDrops_Type()
)
cgprsAccPtDhcpProxServErrDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServErrDrops.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServErrDrops.setDescription("This object represents the number of times a DHCP proxy server control message is dropped by the Gateway due to some error in the message.")
_CgprsAccPtActiveBearers_Type = Gauge32
_CgprsAccPtActiveBearers_Object = MibTableColumn
cgprsAccPtActiveBearers = _CgprsAccPtActiveBearers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 72),
    _CgprsAccPtActiveBearers_Type()
)
cgprsAccPtActiveBearers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtActiveBearers.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtActiveBearers.setUnits("bearers")
if mibBuilder.loadTexts:
    cgprsAccPtActiveBearers.setDescription("This object indicates the current number of active Bearer on this APN.")
_CgprsAccPtDhcpProxServTxErrDrops_Type = Counter32
_CgprsAccPtDhcpProxServTxErrDrops_Object = MibTableColumn
cgprsAccPtDhcpProxServTxErrDrops = _CgprsAccPtDhcpProxServTxErrDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 73),
    _CgprsAccPtDhcpProxServTxErrDrops_Type()
)
cgprsAccPtDhcpProxServTxErrDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServTxErrDrops.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServTxErrDrops.setDescription("This object represents the number of times an outgoing DHCP proxy server control message is dropped by the Gateway due to some failure in the Gateway.")
_CgprsAccPtDhcpProxServIpAllocErr_Type = Counter32
_CgprsAccPtDhcpProxServIpAllocErr_Object = MibTableColumn
cgprsAccPtDhcpProxServIpAllocErr = _CgprsAccPtDhcpProxServIpAllocErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 74),
    _CgprsAccPtDhcpProxServIpAllocErr_Type()
)
cgprsAccPtDhcpProxServIpAllocErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServIpAllocErr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpProxServIpAllocErr.setDescription("This object represents the number of times an incoming DHCP proxy server control message has been dropped by the Gateway due to IP allocation error in the message.")
_CgprsAccPtDedBearerDeactivations_Type = Counter32
_CgprsAccPtDedBearerDeactivations_Object = MibTableColumn
cgprsAccPtDedBearerDeactivations = _CgprsAccPtDedBearerDeactivations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 75),
    _CgprsAccPtDedBearerDeactivations_Type()
)
cgprsAccPtDedBearerDeactivations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerDeactivations.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerDeactivations.setDescription("This object represents the total number dedicated bearer deactivation request initiated by the Gateway.")
_CgprsAccPtDedBearerQosUpdate_Type = Counter32
_CgprsAccPtDedBearerQosUpdate_Object = MibTableColumn
cgprsAccPtDedBearerQosUpdate = _CgprsAccPtDedBearerQosUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 76),
    _CgprsAccPtDedBearerQosUpdate_Type()
)
cgprsAccPtDedBearerQosUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerQosUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerQosUpdate.setDescription("This object represents the total number of dedicated bearer modification request with QoS change initiated by the Gateway.")
_CgprsAccPtDedBearerSucQosUpdate_Type = Counter32
_CgprsAccPtDedBearerSucQosUpdate_Object = MibTableColumn
cgprsAccPtDedBearerSucQosUpdate = _CgprsAccPtDedBearerSucQosUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 77),
    _CgprsAccPtDedBearerSucQosUpdate_Type()
)
cgprsAccPtDedBearerSucQosUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerSucQosUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerSucQosUpdate.setDescription("This object represents the total number of successful dedicated bearer modification request with QoS change initiated by the Gateway.")
_CgprsAccPtDedBearerNoQosUpdate_Type = Counter32
_CgprsAccPtDedBearerNoQosUpdate_Object = MibTableColumn
cgprsAccPtDedBearerNoQosUpdate = _CgprsAccPtDedBearerNoQosUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 78),
    _CgprsAccPtDedBearerNoQosUpdate_Type()
)
cgprsAccPtDedBearerNoQosUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerNoQosUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerNoQosUpdate.setDescription("This object represents the total number of dedicated bearer modification request without QoS change initiated by the Gateway.")
_CgprsAccPtDedBearerSucNoQosUpdate_Type = Counter32
_CgprsAccPtDedBearerSucNoQosUpdate_Object = MibTableColumn
cgprsAccPtDedBearerSucNoQosUpdate = _CgprsAccPtDedBearerSucNoQosUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 79),
    _CgprsAccPtDedBearerSucNoQosUpdate_Type()
)
cgprsAccPtDedBearerSucNoQosUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerSucNoQosUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDedBearerSucNoQosUpdate.setDescription("This object represents the total number of successful dedicated bearer modification request without QoS change initiated by the Gateway.")
_CgprsAccPtIpv4v6MsActivatedDynamicPdps_Type = Counter32
_CgprsAccPtIpv4v6MsActivatedDynamicPdps_Object = MibTableColumn
cgprsAccPtIpv4v6MsActivatedDynamicPdps = _CgprsAccPtIpv4v6MsActivatedDynamicPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 80),
    _CgprsAccPtIpv4v6MsActivatedDynamicPdps_Type()
)
cgprsAccPtIpv4v6MsActivatedDynamicPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv4v6MsActivatedDynamicPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv4v6MsActivatedDynamicPdps.setDescription("This object indicates the total number of IPv4v6 PDP or Bearer context activation procedures initiated by any MS on this APN.")
_CgprsAccPtIpv4v6MsSuccActivatedDynamicPdps_Type = Counter32
_CgprsAccPtIpv4v6MsSuccActivatedDynamicPdps_Object = MibTableColumn
cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps = _CgprsAccPtIpv4v6MsSuccActivatedDynamicPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 81),
    _CgprsAccPtIpv4v6MsSuccActivatedDynamicPdps_Type()
)
cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps.setDescription("This object indicates the total number of successfully completed IPv4v6 PDP or Bearer context activation procedures initiated by MS on this APN.")
_CgprsAccPtFailMsActivatedPdps_Type = Counter32
_CgprsAccPtFailMsActivatedPdps_Object = MibTableColumn
cgprsAccPtFailMsActivatedPdps = _CgprsAccPtFailMsActivatedPdps_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 82),
    _CgprsAccPtFailMsActivatedPdps_Type()
)
cgprsAccPtFailMsActivatedPdps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtFailMsActivatedPdps.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtFailMsActivatedPdps.setDescription("This object indicates the total number of failed PDP or Bearer context activation procedures initiated by MS on this APN.")
_CgprsAccPtFailPdpUpdate_Type = Counter32
_CgprsAccPtFailPdpUpdate_Object = MibTableColumn
cgprsAccPtFailPdpUpdate = _CgprsAccPtFailPdpUpdate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 83),
    _CgprsAccPtFailPdpUpdate_Type()
)
cgprsAccPtFailPdpUpdate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtFailPdpUpdate.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtFailPdpUpdate.setDescription("This object represents the total number of failed PDP or Bearer context update for the initiated update requests on this APN.")
_CgprsAccPtUpdateRspTimeOut_Type = Counter32
_CgprsAccPtUpdateRspTimeOut_Object = MibTableColumn
cgprsAccPtUpdateRspTimeOut = _CgprsAccPtUpdateRspTimeOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 1, 1, 84),
    _CgprsAccPtUpdateRspTimeOut_Type()
)
cgprsAccPtUpdateRspTimeOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtUpdateRspTimeOut.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtUpdateRspTimeOut.setDescription("This object represents the total number of failed PDP or Bearer context update response not received due to the time out for the initiated update requests on this APN.")
_CgprsAccPtDhcpv6ProxyStatsTable_Object = MibTable
cgprsAccPtDhcpv6ProxyStatsTable = _CgprsAccPtDhcpv6ProxyStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxyStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxyStatsTable.setDescription("This table contains the DHCPv6 proxy server performance statistics for each APN on this Gateway.")
_CgprsAccPtDhcpv6ProxyStatsEntry_Object = MibTableRow
cgprsAccPtDhcpv6ProxyStatsEntry = _CgprsAccPtDhcpv6ProxyStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1)
)
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxyStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxyStatsEntry.setDescription("There is an entry in this table for each APN in the Gateway.")
_CgprsAccPtDhcpv6ProxInforeqRcvd_Type = Counter32
_CgprsAccPtDhcpv6ProxInforeqRcvd_Object = MibTableColumn
cgprsAccPtDhcpv6ProxInforeqRcvd = _CgprsAccPtDhcpv6ProxInforeqRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 1),
    _CgprsAccPtDhcpv6ProxInforeqRcvd_Type()
)
cgprsAccPtDhcpv6ProxInforeqRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxInforeqRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxInforeqRcvd.setDescription("This object represents the total number of DHCPv6 information request message handled by the Gateway's DHCPv6 proxy-client.")
_CgprsAccPtDhcpv6ProxInforeqRply_Type = Counter32
_CgprsAccPtDhcpv6ProxInforeqRply_Object = MibTableColumn
cgprsAccPtDhcpv6ProxInforeqRply = _CgprsAccPtDhcpv6ProxInforeqRply_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 2),
    _CgprsAccPtDhcpv6ProxInforeqRply_Type()
)
cgprsAccPtDhcpv6ProxInforeqRply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxInforeqRply.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxInforeqRply.setDescription("This object represents the total number of DHCPv6 response message sent by the Gateway's DHCPv6 proxy-client.")
_CgprsAccPtDhcpv6ProxInforeqLocRply_Type = Counter32
_CgprsAccPtDhcpv6ProxInforeqLocRply_Object = MibTableColumn
cgprsAccPtDhcpv6ProxInforeqLocRply = _CgprsAccPtDhcpv6ProxInforeqLocRply_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 3),
    _CgprsAccPtDhcpv6ProxInforeqLocRply_Type()
)
cgprsAccPtDhcpv6ProxInforeqLocRply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxInforeqLocRply.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxInforeqLocRply.setDescription("This object represents the total number of times a local response was sent for the DHCPv6 information request received by the Gateway's DHCPv6 proxy-client.")
_CgprsAccPtDhcpv6ProxIpAllocSuc_Type = Counter32
_CgprsAccPtDhcpv6ProxIpAllocSuc_Object = MibTableColumn
cgprsAccPtDhcpv6ProxIpAllocSuc = _CgprsAccPtDhcpv6ProxIpAllocSuc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 4),
    _CgprsAccPtDhcpv6ProxIpAllocSuc_Type()
)
cgprsAccPtDhcpv6ProxIpAllocSuc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpAllocSuc.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpAllocSuc.setDescription("This object represents the total number of times DHCPv6 IP allocation was successful.")
_CgprsAccPtDhcpv6ProxIpAllocFail_Type = Counter32
_CgprsAccPtDhcpv6ProxIpAllocFail_Object = MibTableColumn
cgprsAccPtDhcpv6ProxIpAllocFail = _CgprsAccPtDhcpv6ProxIpAllocFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 5),
    _CgprsAccPtDhcpv6ProxIpAllocFail_Type()
)
cgprsAccPtDhcpv6ProxIpAllocFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpAllocFail.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpAllocFail.setDescription("This object represents the total number of times DHCPv6 IP allocation was failed.")
_CgprsAccPtDhcpv6ProxIpRelease_Type = Counter32
_CgprsAccPtDhcpv6ProxIpRelease_Object = MibTableColumn
cgprsAccPtDhcpv6ProxIpRelease = _CgprsAccPtDhcpv6ProxIpRelease_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 6),
    _CgprsAccPtDhcpv6ProxIpRelease_Type()
)
cgprsAccPtDhcpv6ProxIpRelease.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpRelease.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpRelease.setDescription("This object represents the total number of times an allocated DHCPv6 IP was released.")
_CgprsAccPtDhcpv6ProxIpRenewFail_Type = Counter32
_CgprsAccPtDhcpv6ProxIpRenewFail_Object = MibTableColumn
cgprsAccPtDhcpv6ProxIpRenewFail = _CgprsAccPtDhcpv6ProxIpRenewFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 7),
    _CgprsAccPtDhcpv6ProxIpRenewFail_Type()
)
cgprsAccPtDhcpv6ProxIpRenewFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpRenewFail.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxIpRenewFail.setDescription("This object represents the total number of times an allocated DHCPv6 IP renewal was failed.")
_CgprsAccPtDhcpv6ProxUnkwnMsg_Type = Counter32
_CgprsAccPtDhcpv6ProxUnkwnMsg_Object = MibTableColumn
cgprsAccPtDhcpv6ProxUnkwnMsg = _CgprsAccPtDhcpv6ProxUnkwnMsg_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 8),
    _CgprsAccPtDhcpv6ProxUnkwnMsg_Type()
)
cgprsAccPtDhcpv6ProxUnkwnMsg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxUnkwnMsg.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxUnkwnMsg.setDescription("This object represents the total number of times an unknown message was handled by the Gateway's DHCPv6 proxy-client.")
_CgprsAccPtDhcpv6ProxErrs_Type = Counter32
_CgprsAccPtDhcpv6ProxErrs_Object = MibTableColumn
cgprsAccPtDhcpv6ProxErrs = _CgprsAccPtDhcpv6ProxErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 2, 1, 9),
    _CgprsAccPtDhcpv6ProxErrs_Type()
)
cgprsAccPtDhcpv6ProxErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxErrs.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxErrs.setDescription("This object represents the total number of times an error has occurred at the Gateway's DHCPv6 proxy-client.")
_CgprsAccPtThruputStatsTable_Object = MibTable
cgprsAccPtThruputStatsTable = _CgprsAccPtThruputStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cgprsAccPtThruputStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtThruputStatsTable.setDescription("This table contains the throughput statistics of each APN on this Gateway.")
_CgprsAccPtThruputStatsEntry_Object = MibTableRow
cgprsAccPtThruputStatsEntry = _CgprsAccPtThruputStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1)
)
cgprsAccPtThruputStatsEntry.setIndexNames(
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIndex"),
    (0, "CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruputInterval"),
)
if mibBuilder.loadTexts:
    cgprsAccPtThruputStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtThruputStatsEntry.setDescription("An entry in this table.")


class _CgprsAccPtThruputInterval_Type(Integer32):
    """Custom type cgprsAccPtThruputInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CgprsAccPtThruputInterval_Type.__name__ = "Integer32"
_CgprsAccPtThruputInterval_Object = MibTableColumn
cgprsAccPtThruputInterval = _CgprsAccPtThruputInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1, 1),
    _CgprsAccPtThruputInterval_Type()
)
cgprsAccPtThruputInterval.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgprsAccPtThruputInterval.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtThruputInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsAccPtThruputInterval.setDescription("This object represents the time interval at which the statistics are sampled. Interval configuration is out of the scope of the MIB and are covered in CISCO-GGSN-MIB.")


class _CgprsAccPtThruPutLastCollected_Type(Integer32):
    """Custom type cgprsAccPtThruPutLastCollected based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CgprsAccPtThruPutLastCollected_Type.__name__ = "Integer32"
_CgprsAccPtThruPutLastCollected_Object = MibTableColumn
cgprsAccPtThruPutLastCollected = _CgprsAccPtThruPutLastCollected_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1, 2),
    _CgprsAccPtThruPutLastCollected_Type()
)
cgprsAccPtThruPutLastCollected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtThruPutLastCollected.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtThruPutLastCollected.setUnits("minutes")
if mibBuilder.loadTexts:
    cgprsAccPtThruPutLastCollected.setDescription("This object represents the delta value between the time when this data is collected and the time it is been retrieved.")
_CgprsAccPtUpstrByteCount_Type = Gauge32
_CgprsAccPtUpstrByteCount_Object = MibTableColumn
cgprsAccPtUpstrByteCount = _CgprsAccPtUpstrByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1, 3),
    _CgprsAccPtUpstrByteCount_Type()
)
cgprsAccPtUpstrByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtUpstrByteCount.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtUpstrByteCount.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtUpstrByteCount.setDescription("This object represents the total payload volume in upstream traffic sent on this APN in the last sampling period specified by cgprsAccPtThruputInterval.")
_CgprsAccPtDownstrByteCount_Type = Gauge32
_CgprsAccPtDownstrByteCount_Object = MibTableColumn
cgprsAccPtDownstrByteCount = _CgprsAccPtDownstrByteCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1, 4),
    _CgprsAccPtDownstrByteCount_Type()
)
cgprsAccPtDownstrByteCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDownstrByteCount.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDownstrByteCount.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsAccPtDownstrByteCount.setDescription("This object represents the total payload volume in downstream traffic sent on this APN in the last sampling period specified by cgprsAccPtThruputInterval.")
_CgprsAccPtUpstrPktCount_Type = Gauge32
_CgprsAccPtUpstrPktCount_Object = MibTableColumn
cgprsAccPtUpstrPktCount = _CgprsAccPtUpstrPktCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1, 5),
    _CgprsAccPtUpstrPktCount_Type()
)
cgprsAccPtUpstrPktCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtUpstrPktCount.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtUpstrPktCount.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtUpstrPktCount.setDescription("This object represents the number of upstream packets sent on this APN in the last sampling period specified by cgprsAccPtThruputInterval.")
_CgprsAccPtDownstrPktCount_Type = Gauge32
_CgprsAccPtDownstrPktCount_Object = MibTableColumn
cgprsAccPtDownstrPktCount = _CgprsAccPtDownstrPktCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 3, 3, 1, 6),
    _CgprsAccPtDownstrPktCount_Type()
)
cgprsAccPtDownstrPktCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsAccPtDownstrPktCount.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDownstrPktCount.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsAccPtDownstrPktCount.setDescription("This object represents the number of downstream packets sent on this APN in the last sampling period specified by cgprsAccPtThruputInterval.")
_CiscoGprsAccPtNotifInfo_ObjectIdentity = ObjectIdentity
ciscoGprsAccPtNotifInfo = _CiscoGprsAccPtNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 4)
)
_CgprsAccPtMsAddrType_Type = InetAddressType
_CgprsAccPtMsAddrType_Object = MibScalar
cgprsAccPtMsAddrType = _CgprsAccPtMsAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 4, 1),
    _CgprsAccPtMsAddrType_Type()
)
cgprsAccPtMsAddrType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgprsAccPtMsAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsAddrType.setDescription("This object specifies the type of Internet address denoted by cgprsAccPtMsAllocAddr, cgprsAccPtMsNewAddr and cgprsAccPtMsTpduDstAddr.")
_CgprsAccPtMsAllocAddr_Type = InetAddress
_CgprsAccPtMsAllocAddr_Object = MibScalar
cgprsAccPtMsAllocAddr = _CgprsAccPtMsAllocAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 4, 2),
    _CgprsAccPtMsAllocAddr_Type()
)
cgprsAccPtMsAllocAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgprsAccPtMsAllocAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsAllocAddr.setDescription("This object specifies the IP address that is assigned to the MS during PDP activation.")
_CgprsAccPtMsNewAddr_Type = InetAddress
_CgprsAccPtMsNewAddr_Object = MibScalar
cgprsAccPtMsNewAddr = _CgprsAccPtMsNewAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 4, 3),
    _CgprsAccPtMsNewAddr_Type()
)
cgprsAccPtMsNewAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgprsAccPtMsNewAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsNewAddr.setDescription("This object specifies the fake IP address that is used by the MS.")
_CgprsAccPtMsTpduDstAddr_Type = InetAddress
_CgprsAccPtMsTpduDstAddr_Object = MibScalar
cgprsAccPtMsTpduDstAddr = _CgprsAccPtMsTpduDstAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 1, 4, 4),
    _CgprsAccPtMsTpduDstAddr_Type()
)
cgprsAccPtMsTpduDstAddr.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cgprsAccPtMsTpduDstAddr.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMsTpduDstAddr.setDescription("This object specifies the upstream TPDU destination address used by a MS that falls in the reserved range of IP addresses for PLMN devices.")
_CgprsAccPtMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cgprsAccPtMIBNotificationPrefix = _CgprsAccPtMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2)
)
_CgprsAccPtMIBNotifications_ObjectIdentity = ObjectIdentity
cgprsAccPtMIBNotifications = _CgprsAccPtMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2, 0)
)
_CgprsAccPtConformances_ObjectIdentity = ObjectIdentity
cgprsAccPtConformances = _CgprsAccPtConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3)
)
_CgprsAccPtMIBCompliances_ObjectIdentity = ObjectIdentity
cgprsAccPtMIBCompliances = _CgprsAccPtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1)
)
_CgprsAccPtMIBGroups_ObjectIdentity = ObjectIdentity
cgprsAccPtMIBGroups = _CgprsAccPtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2)
)
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtExtEntry")
)
cgprsAccPtExtEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtGenServerConfigEntry")
)
cgprsAccPtGenServerConfigEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtImsConfigEntry")
)
cgprsAccPtImsConfigEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtCacEntry")
)
cgprsAccPtCacEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtRouteProbeEntry")
)
cgprsAccPtRouteProbeEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtIpv6Entry")
)
cgprsAccPtIpv6Entry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtStatisticsEntry")
)
cgprsAccPtStatisticsEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())
cgprsAccPtEntry.registerAugmentions(
    ("CISCO-GPRS-ACC-PT-MIB",
     "cgprsAccPtDhcpv6ProxyStatsEntry")
)
cgprsAccPtDhcpv6ProxyStatsEntry.setIndexNames(*cgprsAccPtEntry.getIndexNames())

# Managed Objects groups

cgprsAccPtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 1)
)
cgprsAccPtMIBGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRowStatus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMode"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpAddressPool"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDHCPServerPri"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDHCPServerSec"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDHCPGwAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRadiusServerPri"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRadiusServerSec"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListGroupIn"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListGroupOut"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIfIndex"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIfNextHop"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAccessViolation"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSubrRequired"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitiated"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpAddrAllocations"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUsers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIdlePdpPurgeTimer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtBlockMsRoaming"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAnonymousUserName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAnonymousUserPassword"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsIsdnSuppressed"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsIsdnSuppressedValue"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAuthServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAccountServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAccountingEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAggregRowStatus"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtMIBGroup.setDescription("A collection of objects providing APN configurations.")

cgprsAccPtCfgNotifGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 2)
)
cgprsAccPtCfgNotifGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifAccPtIndex"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifReason"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifHistMax"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifLatestIndex"))
)
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotifGroup.setDescription("A collection of objects providing GPRS access point configuration change event related information.")

cgprsAccPtStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 3)
)
cgprsAccPtStatisticsGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGgsnDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccGgsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtActivePdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpstreamTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDownstreamTrafficVol"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroup.setDescription("A collection of objects providing GPRS access point performance statistics. This is obsoleted by cgprsAccPtStatisticsGroupRev1.")

cgprsAccPtMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 4)
)
cgprsAccPtMIBGroupRev1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRowStatus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMode"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpAddressPool"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDHCPServerPri"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDHCPServerSec"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDHCPGwAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListGroupIn"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListGroupOut"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAccessViolation"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSubrRequired"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitiated"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpAddrAllocations"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIdlePdpPurgeTimer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtBlockMsRoaming"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAnonymousUserName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAnonymousUserPassword"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsIsdnSuppressed"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsIsdnSuppressedValue"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAuthServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAccountServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAccountingEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVrfName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpAddrSpace"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPppRegenEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPppRegenMaxSessions"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPppRegenSetupTime"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAutoAggregation"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAggregRowStatus"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBGroupRev1.setDescription("A collection of objects providing APN configurations.")

cgprsAccPtExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 5)
)
cgprsAccPtExtMIBGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListInEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListOutEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGtpRespMesgWaitAcctng"))
)
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroup.setDescription("A collection of objects providing APN configurations.")

cgprsAccPtExtMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 7)
)
cgprsAccPtExtMIBGroupRev1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListInEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListOutEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGtpRespMesgWaitAcctng"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsiSuppressed"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyUpStrTpduSrcAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyUpStrTpduDstAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilAddrTyp"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilAddr"))
)
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupRev1.setDescription("A collection of objects providing APN configurations. This is obsoleted by cgprsAccPtExtMIBGroupRev2.")

cgprsAccPtStatisticsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 8)
)
cgprsAccPtStatisticsGroupRev1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGgsnDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccGgsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtActivePdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpstreamTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDownstreamTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSourceAddrViolTpdus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDestAddrViolTpdus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilTraffic"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupRev1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupRev1.setDescription("A collection of objects providing GPRS access point performance statistics. This is deprecated by cgprsAccPtStatisticsGroupRev2.")

cgprsAccPtExtMIBGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 9)
)
cgprsAccPtExtMIBGroupRev2.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListInEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListOutEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGtpRespMesgWaitAcctng"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyUpStrTpduSrcAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyUpStrTpduDstAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilAddrTyp"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuppressRadiusAttribs"))
)
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupRev2.setDescription("A collection of objects providing APN configurations. This is deprecated by cgprsAccPtExtMIBGroupRev3.")

cgprsAccPtExtMIBGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 10)
)
cgprsAccPtExtMIBGroupRev3.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListInEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIPAccListOutEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGtpRespMesgWaitAcctng"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyUpStrTpduSrcAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyUpStrTpduDstAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilAddrTyp"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuppressRadiusAttribs"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtInterimAccountinEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSetRadiusAttributes"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtOperationMode"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAbsoluteSessionTimer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRadiusAttrNasId"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPdpInServicePolicyName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPdpOutServicePolicyNam"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPppRegenVerifyDomain"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpAddrLocalPoolName"))
)
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupRev3.setDescription("A collection of objects providing APN configurations.")

cgprsAccPtGenServerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 11)
)
cgprsAccPtGenServerGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDnsServerAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPriDnsServer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSecDnsServer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetbiosServerAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPriNetbiosServer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSecNetbiosServer"))
)
if mibBuilder.loadTexts:
    cgprsAccPtGenServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtGenServerGroup.setDescription("A collection of objects providing address of generic server configurations on the APN.")

cgprsAccPtImsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 12)
)
cgprsAccPtImsGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPCscfGroupName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsSigAccGroupIn"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsSigAccGroupOut"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRejNonImsPdp"))
)
if mibBuilder.loadTexts:
    cgprsAccPtImsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtImsGroup.setDescription("A collection of objects providing IMS configurations under APN.")

cgprsAccPtChargingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 13)
)
cgprsAccPtChargingGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChgProfile"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChgProfOverride"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChgProfRowStatus"))
)
if mibBuilder.loadTexts:
    cgprsAccPtChargingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtChargingGroup.setDescription("A collection of objects providing Charging configurations under APN.")

cgprsAccPtCacGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 14)
)
cgprsAccPtCacGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacPolicyName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacUpStrBandWidthPool"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacDnStrBandWidthPool"))
)
if mibBuilder.loadTexts:
    cgprsAccPtCacGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtCacGroup.setDescription("A collection of objects providing CAC configurations under APN.")

cgprsAccPtRouteProbeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 15)
)
cgprsAccPtRouteProbeGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRpDestAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRpDestAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRpProtocol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRpDestPort"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRpTtl"))
)
if mibBuilder.loadTexts:
    cgprsAccPtRouteProbeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtRouteProbeGroup.setDescription("A collection of objects providing configurations for route probe feature.")

cgprsAccPtStatisticsGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 16)
)
cgprsAccPtStatisticsGroupRev2.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGgsnDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccGgsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtActivePdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSourceAddrViolTpdus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDestAddrViolTpdus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilTraffic"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRevUpstreamTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRevDownstrTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpstreamPacketCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDownstreamPacketCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpAddrRequests"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccDhcpAddrRequests"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpAddrReleases"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupRev2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupRev2.setDescription("A collection of objects providing GPRS access point performance statistics per name. This is deprecated by cgprsAccPtStatisticsGroupRev3.")

cgprsAccPtThruPutGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 17)
)
cgprsAccPtThruPutGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutLastCollected"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpstrByteCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDownstrByteCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpstrPktCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDownstrPktCount"))
)
if mibBuilder.loadTexts:
    cgprsAccPtThruPutGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtThruPutGroup.setDescription("A collection of objects providing throughput statistics per APN.")

cgprsAccPtNotifInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 18)
)
cgprsAccPtNotifInfoGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsAllocAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsNewAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsTpduDstAddr"))
)
if mibBuilder.loadTexts:
    cgprsAccPtNotifInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtNotifInfoGroup.setDescription("A collection of objects providing notification info on an APN.")

cgprsAccPtMIBR60Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 20)
)
cgprsAccPtMIBR60Group.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtServiceAware"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAdvDownlinkNextHopAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAdvDownlinkNextHopAddr"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR60Group.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR60Group.setDescription("A collection of objects added as a part of GGSN R6.0 release.")

cgprsAccPtIpv6Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 21)
)
cgprsAccPtIpv6Group.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6BaseVTemplate"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6DnsAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6DnsPriAddress"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6DnsSecAddress"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Enable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Exclusive"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6AccessGroupDown"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6AccessGroupUp"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6AddrPool"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6AddrLocalPoolName"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Redirect"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6RedirectAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6RedirectAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6SecurityVerifySrc"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6SecurityVerifyDst"))
)
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Group.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6Group.setDescription("A collection of objects providing configurations for IPv6 feature.")

cgprsAccPtStatisticsGroupRev3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 22)
)
cgprsAccPtStatisticsGroupRev3.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGgsnDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccGgsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtActivePdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSourceAddrViolTpdus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDestAddrViolTpdus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRedirInterMobilTraffic"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRevUpstreamTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRevDownstrTrafficVol"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpstreamPacketCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDownstreamPacketCount"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpAddrRequests"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccDhcpAddrRequests"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpAddrReleases"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6MsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6MsSuccActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6NetworkInitDeactPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6NetworkInitDeactSuccPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6MsActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6MsSuccActivatedDynPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6MsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6MsSuccDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6GgsnDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6GgsnSuccDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6UpstreamTrafficVolume"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6DownstreamTrafficVolume"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6UpstreamPackets"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6DownstreamPackets"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupRev3.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupRev3.setDescription("A collection of objects providing GPRS access point performance statistics per name.")

cgprsAccPtPcscfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 23)
)
cgprsAccPtPcscfGroup.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfServerGroupName")
)
if mibBuilder.loadTexts:
    cgprsAccPtPcscfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtPcscfGroup.setDescription("A collection of pcscf related objects.")

cgprsAccPtMIBR80Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 24)
)
cgprsAccPtMIBR80Group.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGtpUpdateFailDelete"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAccountInterPeriod"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR80Group.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR80Group.setDescription("A collection of config objects added for GGSN 8.0.")

cgprsAccPtStatisticsGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 25)
)
cgprsAccPtStatisticsGroupSup1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPdpUpdateReqSent"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccPdpUpdateResRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCoaRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCoaSuccess"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDtEnabled"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup1.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup1.setDescription("A collection of objects providing GPRS access point performance statistics per name. This is deprecated by cgprsAccPtStatisticsGroupSup2.")

cgprsAccPtMIBR80GroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 26)
)
cgprsAccPtMIBR80GroupSup1.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAaaAccountInterRadius")
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR80GroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR80GroupSup1.setDescription("A collection of config objects added for GGSN 8.0.")

cgprsAccPtMIBR90Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 27)
)
cgprsAccPtMIBR90Group.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGxEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfLoadBalance"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkBehindMsEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMaxSubnetsBehindMobile"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR90Group.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR90Group.setDescription("A collection of config objects added for GGSN 9.0. This is deprecated by cgprsAccPtMIBR90GroupRev1.")

cgprsAccPtStatisticsGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 28)
)
cgprsAccPtStatisticsGroupSup2.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPdpUpdateReqSent"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccPdpUpdateResRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCoaRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCoaSuccess"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDtEnabled"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotalBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotRmtInitCreateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccRmtInitCreateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitDeleteBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotNetworkInitUpdateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitUpdateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotNetworkInitCreateDedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitCreateDedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotRmtInitModifyBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccRmtInitModifyBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotNetworkInitCreateIPv6DedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitCreateIPv6DedBearers"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup2.setDescription("A collection of objects providing GPRS access point performance statistics per name. This is deprecated by cgprsAccPtStatisticsGroupSup3.")

cgprsAccPtMIBR92Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 29)
)
cgprsAccPtMIBR92Group.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingRecordType")
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR92Group.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR92Group.setDescription("A collection of config objects added for GGSN.")

cgprsAccPtMIBR90GroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 30)
)
cgprsAccPtMIBR90GroupRev1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGxEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfLoadBalance"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkBehindMsEnable"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMaxSubnetsBehindMobile"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGrp"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR90GroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR90GroupRev1.setDescription("A collection of config objects added for GGSN.")

cgprsAccPtMIBR100Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 31)
)
cgprsAccPtMIBR100Group.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtAggregCsgGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCsgGroupRowStatus"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpAddrPoolNoRedistribute"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBR100Group.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtMIBR100Group.setDescription("A collection of config objects added for providing the name of the CSG Group and allowing the redistribution of routes from PCOP to the SUP (Supervisor).")

cgprsAccPtStatisticsGroupSup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 32)
)
cgprsAccPtStatisticsGroupSup3.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPdpUpdateReqSent"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccPdpUpdateResRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCoaRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCoaSuccess"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDtEnabled"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotalBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotRmtInitCreateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccRmtInitCreateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNetworkInitDeleteBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotNetworkInitUpdateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitUpdateBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotNetworkInitCreateDedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitCreateDedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotRmtInitModifyBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccRmtInitModifyBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtTotNetworkInitCreateIPv6DedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSuccNetworkInitCreateIPv6DedBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtv4v6MsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtv4v6SuccMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtv4v6MsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtv4v6SuccMsDeactivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtv4v6ActDedbearerPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtv4v6SuccActDedbearerPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServDiscover"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServRequest"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServDeclines"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServRelease"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServOffer"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServAcks"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServNaks"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServInform"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServUnknowMsg"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServRetryDrops"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServErrDrops"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup3.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup3.setDescription("A collection of objects providing GPRS access point performance statistics per name.")

cgprsAccPtExtMIBGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 33)
)
cgprsAccPtExtMIBGroupSup1.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDualAddrEnabled")
)
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupSup1.setDescription("This group supplements cgprsAccPtExtMIBGroupRev3 to provide dual stack APN configurations.")

cgprsAccPtIpv6GroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 34)
)
cgprsAccPtIpv6GroupSup1.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6AddrAllocations")
)
if mibBuilder.loadTexts:
    cgprsAccPtIpv6GroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtIpv6GroupSup1.setDescription("This group supplements cgprsAccPtIpv6Group to provide Ipv6 address allocation status.")

cgprsAccPtStatisticsGroupSup4 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 35)
)
cgprsAccPtStatisticsGroupSup4.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtActiveBearers"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServTxErrDrops"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpProxServIpAllocErr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDedBearerDeactivations"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDedBearerQosUpdate"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDedBearerSucQosUpdate"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDedBearerNoQosUpdate"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDedBearerSucNoQosUpdate"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup4.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup4.setDescription("A collection of objects providing GPRS access point performance statistics per name.")

cgprsAccPtDhcpv6ProxyStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 36)
)
cgprsAccPtDhcpv6ProxyStatsGroup.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxInforeqRcvd"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxInforeqRply"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxInforeqLocRply"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxIpAllocSuc"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxIpAllocFail"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxIpRelease"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxIpRenewFail"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxUnkwnMsg"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxErrs"))
)
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxyStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtDhcpv6ProxyStatsGroup.setDescription("A collection of objects providing DHCPv6 proxy server performance statistics for each GPRS access point.")

cgprsAccPtExtMIBGroupSup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 37)
)
cgprsAccPtExtMIBGroupSup2.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtVerifyDownlinkAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxClientIntf"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccptDhcpv6RapidCommit"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccptDhcpv6PoolName"))
)
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupSup2.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtExtMIBGroupSup2.setDescription("This group supplements cgprsAccPtExtMIBGroupRev3 to provide APN configurations.")

cgprsAccPtStatisticsGroupSup5 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 38)
)
cgprsAccPtStatisticsGroupSup5.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv4v6MsActivatedDynamicPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup5.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup5.setDescription("A collection of objects providing GPRS access point performance statistics per name.")

cgprsAccPtStatisticsGroupSup6 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 39)
)
cgprsAccPtStatisticsGroupSup6.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtFailMsActivatedPdps"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtFailPdpUpdate"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtUpdateRspTimeOut"))
)
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup6.setStatus("current")
if mibBuilder.loadTexts:
    cgprsAccPtStatisticsGroupSup6.setDescription("A collection of objects providing GPRS access point performance statistics per name.")


# Notification objects

cgprsAccPtCfgNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2, 0, 1)
)
cgprsAccPtCfgNotif.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifAccPtIndex"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifReason"))
)
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtCfgNotif.setDescription("A notification of this type is generated when an entry is generated in the cgprsAccPtCfgNotifHistTable and cgprsAccPtCfgNotifEnable is set to true.")

cgprsAccPtSecSrcViolNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2, 0, 2)
)
cgprsAccPtSecSrcViolNotif.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifAccPtIndex"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsAllocAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsNewAddr"))
)
if mibBuilder.loadTexts:
    cgprsAccPtSecSrcViolNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtSecSrcViolNotif.setDescription("A notification of this type is generated when security violation as specified by cgprsAccPtVerifyUpStrTpduSrcAddr occurs on an APN.")

cgprsAccPtSecDestViolNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2, 0, 3)
)
cgprsAccPtSecDestViolNotif.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifAccPtIndex"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsAddrType"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsAllocAddr"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMsTpduDstAddr"))
)
if mibBuilder.loadTexts:
    cgprsAccPtSecDestViolNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtSecDestViolNotif.setDescription("A notification of this type is generated when security violation as specified by cgprsAccPtVerifyUpStrTpduDstAddr occurs on an APN.")

cgprsAccPtMaintenanceNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2, 0, 4)
)
cgprsAccPtMaintenanceNotif.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifAccPtIndex")
)
if mibBuilder.loadTexts:
    cgprsAccPtMaintenanceNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMaintenanceNotif.setDescription("A notification of this type is generated when APN is placed in maintenance mode which is specified by cgprsAccPtOperationMode.")

cgprsAccPtInServiceNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 2, 0, 5)
)
cgprsAccPtInServiceNotif.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifAccPtIndex")
)
if mibBuilder.loadTexts:
    cgprsAccPtInServiceNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtInServiceNotif.setDescription("A notification of this type is generated when APN is placed in in-service mode which is specified by cgprsAccPtOperationMode.")


# Notifications groups

cgprsAccPtMIBNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 6)
)
cgprsAccPtMIBNotifGroup.setObjects(
    ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotif")
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBNotifGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBNotifGroup.setDescription("A collection of objects providing GPRS access point notifications.")

cgprsAccPtMIBNotifGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 2, 19)
)
cgprsAccPtMIBNotifGroupRev1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotif"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSecSrcViolNotif"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtSecDestViolNotif"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMaintenanceNotif"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtInServiceNotif"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBNotifGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBNotifGroupRev1.setDescription("A collection of objects providing GPRS access point notifications.")


# Agent capabilities


# Module compliance

cgprsAccPtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 1)
)
cgprsAccPtMIBCompliance.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBCompliance.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")

cgprsAccPtMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 2)
)
cgprsAccPtMIBComplianceRev1.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev1.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")

cgprsAccPtMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 3)
)
cgprsAccPtMIBComplianceRev2.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev2.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev2.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is obsoleted by cgprsAccPtMIBComplianceRev3.")

cgprsAccPtMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 4)
)
cgprsAccPtMIBComplianceRev3.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroup"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev3.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is deprecated by cgprsAccPtMIBComplianceRev4.")

cgprsAccPtMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 5)
)
cgprsAccPtMIBComplianceRev4.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev4.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")

cgprsAccPtMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 6)
)
cgprsAccPtMIBComplianceRev5.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev5.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")

cgprsAccPtMIBComplianceRev6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 7)
)
cgprsAccPtMIBComplianceRev6.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtImsGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev6.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")

cgprsAccPtMIBComplianceRev7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 8)
)
cgprsAccPtMIBComplianceRev7.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev7.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")

cgprsAccPtMIBComplianceRev8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 9)
)
cgprsAccPtMIBComplianceRev8.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup1"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev8.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is deprecated by cgprsAccPtMIBComplianceRev9.")

cgprsAccPtMIBComplianceRev9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 10)
)
cgprsAccPtMIBComplianceRev9.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev9.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is deprecated by cgprsAccPtMIBComplianceRev10.")

cgprsAccPtMIBComplianceRev10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 11)
)
cgprsAccPtMIBComplianceRev10.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR90Group"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev10.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev10.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is deprecated by cgprsAccPtMIBComplianceRev11.")

cgprsAccPtMIBComplianceRev11 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 12)
)
cgprsAccPtMIBComplianceRev11.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR92Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR90GroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR100Group"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev11.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev11.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is deprecated by cgprsAccPtMIBComplianceRev12.")

cgprsAccPtMIBComplianceRev12 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 13)
)
cgprsAccPtMIBComplianceRev12.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR92Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR90GroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR100Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6GroupSup1"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev12.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev12.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is deprecated by cgprsAccPtMIBComplianceRev13.")

cgprsAccPtMIBComplianceRev13 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 14)
)
cgprsAccPtMIBComplianceRev13.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup4"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR92Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR90GroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR100Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxyStatsGroup"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev13.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev13.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is superceded by cgprsAccPtMIBComplianceRev14.")

cgprsAccPtMIBComplianceRev14 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 15)
)
cgprsAccPtMIBComplianceRev14.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR92Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR90GroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR100Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup4"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxyStatsGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup5"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev14.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev14.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB. This is superceded by cgprsAccPtMIBComplianceRev15.")

cgprsAccPtMIBComplianceRev15 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 183, 3, 1, 16)
)
cgprsAccPtMIBComplianceRev15.setObjects(
      *(("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCfgNotifGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtGenServerGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtChargingGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtCacGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtRouteProbeGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtThruPutGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtNotifInfoGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBNotifGroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR60Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupRev3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtPcscfGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR80GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR92Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR90GroupRev1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtMIBR100Group"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup3"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtIpv6GroupSup1"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup4"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtDhcpv6ProxyStatsGroup"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtExtMIBGroupSup2"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup5"),
        ("CISCO-GPRS-ACC-PT-MIB", "cgprsAccPtStatisticsGroupSup6"))
)
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev15.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsAccPtMIBComplianceRev15.setDescription("The compliance statements for entities which implement the CISCO-GPRS-ACC-PT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GPRS-ACC-PT-MIB",
    **{"AccessControlListId": AccessControlListId,
       "AccessControlListOrZero": AccessControlListOrZero,
       "AccessControlListName": AccessControlListName,
       "ciscoGprsAccPtMIB": ciscoGprsAccPtMIB,
       "ciscoGprsAccPtMIBObjects": ciscoGprsAccPtMIBObjects,
       "ciscoGprsAccPtConfig": ciscoGprsAccPtConfig,
       "cgprsAccPtTable": cgprsAccPtTable,
       "cgprsAccPtEntry": cgprsAccPtEntry,
       "cgprsAccPtIndex": cgprsAccPtIndex,
       "cgprsAccPtRowStatus": cgprsAccPtRowStatus,
       "cgprsAccPtName": cgprsAccPtName,
       "cgprsAccPtMode": cgprsAccPtMode,
       "cgprsAccPtIpAddressPool": cgprsAccPtIpAddressPool,
       "cgprsAccPtDHCPServerPri": cgprsAccPtDHCPServerPri,
       "cgprsAccPtDHCPServerSec": cgprsAccPtDHCPServerSec,
       "cgprsAccPtDHCPGwAddr": cgprsAccPtDHCPGwAddr,
       "cgprsAccPtRadiusServerPri": cgprsAccPtRadiusServerPri,
       "cgprsAccPtRadiusServerSec": cgprsAccPtRadiusServerSec,
       "cgprsAccPtIPAccListGroupIn": cgprsAccPtIPAccListGroupIn,
       "cgprsAccPtIPAccListGroupOut": cgprsAccPtIPAccListGroupOut,
       "cgprsAccPtIfIndex": cgprsAccPtIfIndex,
       "cgprsAccPtIfNextHop": cgprsAccPtIfNextHop,
       "cgprsAccPtAccessViolation": cgprsAccPtAccessViolation,
       "cgprsAccPtSubrRequired": cgprsAccPtSubrRequired,
       "cgprsAccPtNetworkInitiated": cgprsAccPtNetworkInitiated,
       "cgprsAccPtIpAddrAllocations": cgprsAccPtIpAddrAllocations,
       "cgprsAccPtUsers": cgprsAccPtUsers,
       "cgprsAccPtIdlePdpPurgeTimer": cgprsAccPtIdlePdpPurgeTimer,
       "cgprsAccPtBlockMsRoaming": cgprsAccPtBlockMsRoaming,
       "cgprsAccPtAnonymousUserName": cgprsAccPtAnonymousUserName,
       "cgprsAccPtAnonymousUserPassword": cgprsAccPtAnonymousUserPassword,
       "cgprsAccPtMsIsdnSuppressed": cgprsAccPtMsIsdnSuppressed,
       "cgprsAccPtMsIsdnSuppressedValue": cgprsAccPtMsIsdnSuppressedValue,
       "cgprsAccPtAaaAuthServerGroup": cgprsAccPtAaaAuthServerGroup,
       "cgprsAccPtAaaAccountServerGroup": cgprsAccPtAaaAccountServerGroup,
       "cgprsAccPtAaaAccountingEnable": cgprsAccPtAaaAccountingEnable,
       "cgprsAccPtType": cgprsAccPtType,
       "cgprsAccPtVrfName": cgprsAccPtVrfName,
       "cgprsAccPtDhcpAddrSpace": cgprsAccPtDhcpAddrSpace,
       "cgprsAccPtPppRegenEnable": cgprsAccPtPppRegenEnable,
       "cgprsAccPtPppRegenMaxSessions": cgprsAccPtPppRegenMaxSessions,
       "cgprsAccPtPppRegenSetupTime": cgprsAccPtPppRegenSetupTime,
       "cgprsAccPtAutoAggregation": cgprsAccPtAutoAggregation,
       "cgprsAccPtPcscfServerGroupName": cgprsAccPtPcscfServerGroupName,
       "cgprsAccPtAggregTable": cgprsAccPtAggregTable,
       "cgprsAccPtAggregEntry": cgprsAccPtAggregEntry,
       "cgprsAccPtAggregIpAddrType": cgprsAccPtAggregIpAddrType,
       "cgprsAccPtAggregIpAddr": cgprsAccPtAggregIpAddr,
       "cgprsAccPtAggregIpMask": cgprsAccPtAggregIpMask,
       "cgprsAccPtAggregRowStatus": cgprsAccPtAggregRowStatus,
       "cgprsAccPtAggregCsgGroup": cgprsAccPtAggregCsgGroup,
       "cgprsAccPtExtTable": cgprsAccPtExtTable,
       "cgprsAccPtExtEntry": cgprsAccPtExtEntry,
       "cgprsAccPtIPAccListInEnable": cgprsAccPtIPAccListInEnable,
       "cgprsAccPtIPAccListOutEnable": cgprsAccPtIPAccListOutEnable,
       "cgprsAccPtGtpRespMesgWaitAcctng": cgprsAccPtGtpRespMesgWaitAcctng,
       "cgprsAccPtImsiSuppressed": cgprsAccPtImsiSuppressed,
       "cgprsAccPtVerifyUpStrTpduSrcAddr": cgprsAccPtVerifyUpStrTpduSrcAddr,
       "cgprsAccPtVerifyUpStrTpduDstAddr": cgprsAccPtVerifyUpStrTpduDstAddr,
       "cgprsAccPtRedirInterMobilAddrTyp": cgprsAccPtRedirInterMobilAddrTyp,
       "cgprsAccPtRedirInterMobilAddr": cgprsAccPtRedirInterMobilAddr,
       "cgprsAccPtSuppressRadiusAttribs": cgprsAccPtSuppressRadiusAttribs,
       "cgprsAccPtInterimAccountinEnable": cgprsAccPtInterimAccountinEnable,
       "cgprsAccPtSetRadiusAttributes": cgprsAccPtSetRadiusAttributes,
       "cgprsAccPtOperationMode": cgprsAccPtOperationMode,
       "cgprsAccPtAbsoluteSessionTimer": cgprsAccPtAbsoluteSessionTimer,
       "cgprsAccPtRadiusAttrNasId": cgprsAccPtRadiusAttrNasId,
       "cgprsAccPtPdpInServicePolicyName": cgprsAccPtPdpInServicePolicyName,
       "cgprsAccPtPdpOutServicePolicyNam": cgprsAccPtPdpOutServicePolicyNam,
       "cgprsAccPtPppRegenVerifyDomain": cgprsAccPtPppRegenVerifyDomain,
       "cgprsAccPtIpAddrLocalPoolName": cgprsAccPtIpAddrLocalPoolName,
       "cgprsAccPtServiceAware": cgprsAccPtServiceAware,
       "cgprsAccPtAdvDownlinkNextHopAddrType": cgprsAccPtAdvDownlinkNextHopAddrType,
       "cgprsAccPtAdvDownlinkNextHopAddr": cgprsAccPtAdvDownlinkNextHopAddr,
       "cgprsAccPtGtpUpdateFailDelete": cgprsAccPtGtpUpdateFailDelete,
       "cgprsAccPtAaaAccountInterPeriod": cgprsAccPtAaaAccountInterPeriod,
       "cgprsAccPtAaaAccountInterRadius": cgprsAccPtAaaAccountInterRadius,
       "cgprsAccPtGxEnable": cgprsAccPtGxEnable,
       "cgprsAccPtPcscfLoadBalance": cgprsAccPtPcscfLoadBalance,
       "cgprsAccPtNetworkBehindMsEnable": cgprsAccPtNetworkBehindMsEnable,
       "cgprsAccPtMaxSubnetsBehindMobile": cgprsAccPtMaxSubnetsBehindMobile,
       "cgprsAccPtChargingRecordType": cgprsAccPtChargingRecordType,
       "cgprsAccPtChargingGrp": cgprsAccPtChargingGrp,
       "cgprsAccPtIpAddrPoolNoRedistribute": cgprsAccPtIpAddrPoolNoRedistribute,
       "cgprsAccPtDualAddrEnabled": cgprsAccPtDualAddrEnabled,
       "cgprsAccPtVerifyDownlinkAddr": cgprsAccPtVerifyDownlinkAddr,
       "cgprsAccPtGenServerConfigs": cgprsAccPtGenServerConfigs,
       "cgprsAccPtGenServerConfigTable": cgprsAccPtGenServerConfigTable,
       "cgprsAccPtGenServerConfigEntry": cgprsAccPtGenServerConfigEntry,
       "cgprsAccPtDnsServerAddrType": cgprsAccPtDnsServerAddrType,
       "cgprsAccPtPriDnsServer": cgprsAccPtPriDnsServer,
       "cgprsAccPtSecDnsServer": cgprsAccPtSecDnsServer,
       "cgprsAccPtNetbiosServerAddrType": cgprsAccPtNetbiosServerAddrType,
       "cgprsAccPtPriNetbiosServer": cgprsAccPtPriNetbiosServer,
       "cgprsAccPtSecNetbiosServer": cgprsAccPtSecNetbiosServer,
       "cgprsAccPtImsConfigs": cgprsAccPtImsConfigs,
       "cgprsAccPtImsConfigTable": cgprsAccPtImsConfigTable,
       "cgprsAccPtImsConfigEntry": cgprsAccPtImsConfigEntry,
       "cgprsAccPtImsEnable": cgprsAccPtImsEnable,
       "cgprsAccPtPCscfGroupName": cgprsAccPtPCscfGroupName,
       "cgprsAccPtImsSigAccGroupIn": cgprsAccPtImsSigAccGroupIn,
       "cgprsAccPtImsSigAccGroupOut": cgprsAccPtImsSigAccGroupOut,
       "cgprsAccPtRejNonImsPdp": cgprsAccPtRejNonImsPdp,
       "cgprsAccPtChargingParams": cgprsAccPtChargingParams,
       "cgprsAccPtChgProfTable": cgprsAccPtChgProfTable,
       "cgprsAccPtChgProfEntry": cgprsAccPtChgProfEntry,
       "cgprsAccPtMsType": cgprsAccPtMsType,
       "cgprsAccPtChgProfile": cgprsAccPtChgProfile,
       "cgprsAccPtChgProfOverride": cgprsAccPtChgProfOverride,
       "cgprsAccPtChgProfRowStatus": cgprsAccPtChgProfRowStatus,
       "cgprsAccPtCacConfigs": cgprsAccPtCacConfigs,
       "cgprsAccPtCacTable": cgprsAccPtCacTable,
       "cgprsAccPtCacEntry": cgprsAccPtCacEntry,
       "cgprsAccPtCacPolicyName": cgprsAccPtCacPolicyName,
       "cgprsAccPtCacUpStrBandWidthPool": cgprsAccPtCacUpStrBandWidthPool,
       "cgprsAccPtCacDnStrBandWidthPool": cgprsAccPtCacDnStrBandWidthPool,
       "cgprsAccPtRouteProbeConfigs": cgprsAccPtRouteProbeConfigs,
       "cgprsAccPtRouteProbeTable": cgprsAccPtRouteProbeTable,
       "cgprsAccPtRouteProbeEntry": cgprsAccPtRouteProbeEntry,
       "cgprsAccPtRpDestAddrType": cgprsAccPtRpDestAddrType,
       "cgprsAccPtRpDestAddr": cgprsAccPtRpDestAddr,
       "cgprsAccPtRpProtocol": cgprsAccPtRpProtocol,
       "cgprsAccPtRpDestPort": cgprsAccPtRpDestPort,
       "cgprsAccPtRpTtl": cgprsAccPtRpTtl,
       "cgprsAccPtIpv6Configs": cgprsAccPtIpv6Configs,
       "cgprsAccPtIpv6Table": cgprsAccPtIpv6Table,
       "cgprsAccPtIpv6Entry": cgprsAccPtIpv6Entry,
       "cgprsAccPtIpv6BaseVTemplate": cgprsAccPtIpv6BaseVTemplate,
       "cgprsAccPtIpv6DnsAddrType": cgprsAccPtIpv6DnsAddrType,
       "cgprsAccPtIpv6DnsPriAddress": cgprsAccPtIpv6DnsPriAddress,
       "cgprsAccPtIpv6DnsSecAddress": cgprsAccPtIpv6DnsSecAddress,
       "cgprsAccPtIpv6Enable": cgprsAccPtIpv6Enable,
       "cgprsAccPtIpv6Exclusive": cgprsAccPtIpv6Exclusive,
       "cgprsAccPtIpv6AccessGroupDown": cgprsAccPtIpv6AccessGroupDown,
       "cgprsAccPtIpv6AccessGroupUp": cgprsAccPtIpv6AccessGroupUp,
       "cgprsAccPtIpv6AddrPool": cgprsAccPtIpv6AddrPool,
       "cgprsAccPtIpv6AddrLocalPoolName": cgprsAccPtIpv6AddrLocalPoolName,
       "cgprsAccPtIpv6Redirect": cgprsAccPtIpv6Redirect,
       "cgprsAccPtIpv6RedirectAddrType": cgprsAccPtIpv6RedirectAddrType,
       "cgprsAccPtIpv6RedirectAddr": cgprsAccPtIpv6RedirectAddr,
       "cgprsAccPtIpv6SecurityVerifySrc": cgprsAccPtIpv6SecurityVerifySrc,
       "cgprsAccPtIpv6SecurityVerifyDst": cgprsAccPtIpv6SecurityVerifyDst,
       "cgprsAccPtIpv6AddrAllocations": cgprsAccPtIpv6AddrAllocations,
       "cgprsAccPtDhcpv6ProxClientIntf": cgprsAccPtDhcpv6ProxClientIntf,
       "cgprsAccptDhcpv6RapidCommit": cgprsAccptDhcpv6RapidCommit,
       "cgprsAccptDhcpv6PoolName": cgprsAccptDhcpv6PoolName,
       "cgprsAccPtCsgGroupTable": cgprsAccPtCsgGroupTable,
       "cgprsAccPtCsgGroupEntry": cgprsAccPtCsgGroupEntry,
       "cgprsAccPtCsgGroupName": cgprsAccPtCsgGroupName,
       "cgprsAccPtCsgGroupRowStatus": cgprsAccPtCsgGroupRowStatus,
       "ciscoGprsAccPtCfgNotifInfo": ciscoGprsAccPtCfgNotifInfo,
       "cgprsAccPtCfgNotifHistTable": cgprsAccPtCfgNotifHistTable,
       "cgprsAccPtCfgNotifHistEntry": cgprsAccPtCfgNotifHistEntry,
       "cgprsAccPtCfgNotifIndex": cgprsAccPtCfgNotifIndex,
       "cgprsAccPtCfgNotifAccPtIndex": cgprsAccPtCfgNotifAccPtIndex,
       "cgprsAccPtCfgNotifReason": cgprsAccPtCfgNotifReason,
       "cgprsAccPtCfgNotifEnable": cgprsAccPtCfgNotifEnable,
       "cgprsAccPtCfgNotifHistMax": cgprsAccPtCfgNotifHistMax,
       "cgprsAccPtCfgNotifLatestIndex": cgprsAccPtCfgNotifLatestIndex,
       "ciscoGprsAccPtStatistics": ciscoGprsAccPtStatistics,
       "cgprsAccPtStatisticsTable": cgprsAccPtStatisticsTable,
       "cgprsAccPtStatisticsEntry": cgprsAccPtStatisticsEntry,
       "cgprsAccPtMsActivatedPdps": cgprsAccPtMsActivatedPdps,
       "cgprsAccPtSuccMsActivatedPdps": cgprsAccPtSuccMsActivatedPdps,
       "cgprsAccPtMsActivatedDynPdps": cgprsAccPtMsActivatedDynPdps,
       "cgprsAccPtSuccMsActivatedDynPdps": cgprsAccPtSuccMsActivatedDynPdps,
       "cgprsAccPtMsDeactivatedPdps": cgprsAccPtMsDeactivatedPdps,
       "cgprsAccPtSuccMsDeactivatedPdps": cgprsAccPtSuccMsDeactivatedPdps,
       "cgprsAccPtNetworkInitPdps": cgprsAccPtNetworkInitPdps,
       "cgprsAccPtSuccNetworkInitPdps": cgprsAccPtSuccNetworkInitPdps,
       "cgprsAccPtGgsnDeactivatedPdps": cgprsAccPtGgsnDeactivatedPdps,
       "cgprsAccPtSuccGgsDeactivatedPdps": cgprsAccPtSuccGgsDeactivatedPdps,
       "cgprsAccPtActivePdps": cgprsAccPtActivePdps,
       "cgprsAccPtUpstreamTrafficVol": cgprsAccPtUpstreamTrafficVol,
       "cgprsAccPtDownstreamTrafficVol": cgprsAccPtDownstreamTrafficVol,
       "cgprsAccPtSourceAddrViolTpdus": cgprsAccPtSourceAddrViolTpdus,
       "cgprsAccPtDestAddrViolTpdus": cgprsAccPtDestAddrViolTpdus,
       "cgprsAccPtRedirInterMobilTraffic": cgprsAccPtRedirInterMobilTraffic,
       "cgprsAccPtRevUpstreamTrafficVol": cgprsAccPtRevUpstreamTrafficVol,
       "cgprsAccPtRevDownstrTrafficVol": cgprsAccPtRevDownstrTrafficVol,
       "cgprsAccPtUpstreamPacketCount": cgprsAccPtUpstreamPacketCount,
       "cgprsAccPtDownstreamPacketCount": cgprsAccPtDownstreamPacketCount,
       "cgprsAccPtDhcpAddrRequests": cgprsAccPtDhcpAddrRequests,
       "cgprsAccPtSuccDhcpAddrRequests": cgprsAccPtSuccDhcpAddrRequests,
       "cgprsAccPtDhcpAddrReleases": cgprsAccPtDhcpAddrReleases,
       "cgprsAccPtIpv6MsActivatedPdps": cgprsAccPtIpv6MsActivatedPdps,
       "cgprsAccPtIpv6MsSuccActivatedPdps": cgprsAccPtIpv6MsSuccActivatedPdps,
       "cgprsAccPtIpv6NetworkInitDeactPdps": cgprsAccPtIpv6NetworkInitDeactPdps,
       "cgprsAccPtIpv6NetworkInitDeactSuccPdps": cgprsAccPtIpv6NetworkInitDeactSuccPdps,
       "cgprsAccPtIpv6MsActivatedDynPdps": cgprsAccPtIpv6MsActivatedDynPdps,
       "cgprsAccPtIpv6MsSuccActivatedDynPdps": cgprsAccPtIpv6MsSuccActivatedDynPdps,
       "cgprsAccPtIpv6MsDeactivatedPdps": cgprsAccPtIpv6MsDeactivatedPdps,
       "cgprsAccPtIpv6MsSuccDeactivatedPdps": cgprsAccPtIpv6MsSuccDeactivatedPdps,
       "cgprsAccPtIpv6GgsnDeactivatedPdps": cgprsAccPtIpv6GgsnDeactivatedPdps,
       "cgprsAccPtIpv6GgsnSuccDeactivatedPdps": cgprsAccPtIpv6GgsnSuccDeactivatedPdps,
       "cgprsAccPtIpv6UpstreamTrafficVolume": cgprsAccPtIpv6UpstreamTrafficVolume,
       "cgprsAccPtIpv6DownstreamTrafficVolume": cgprsAccPtIpv6DownstreamTrafficVolume,
       "cgprsAccPtIpv6UpstreamPackets": cgprsAccPtIpv6UpstreamPackets,
       "cgprsAccPtIpv6DownstreamPackets": cgprsAccPtIpv6DownstreamPackets,
       "cgprsAccPtPdpUpdateReqSent": cgprsAccPtPdpUpdateReqSent,
       "cgprsAccPtSuccPdpUpdateResRcvd": cgprsAccPtSuccPdpUpdateResRcvd,
       "cgprsAccPtCoaRcvd": cgprsAccPtCoaRcvd,
       "cgprsAccPtCoaSuccess": cgprsAccPtCoaSuccess,
       "cgprsAccPtDtEnabled": cgprsAccPtDtEnabled,
       "cgprsAccPtTotalBearers": cgprsAccPtTotalBearers,
       "cgprsAccPtTotRmtInitCreateBearers": cgprsAccPtTotRmtInitCreateBearers,
       "cgprsAccPtSuccRmtInitCreateBearers": cgprsAccPtSuccRmtInitCreateBearers,
       "cgprsAccPtNetworkInitDeleteBearers": cgprsAccPtNetworkInitDeleteBearers,
       "cgprsAccPtTotRmtInitModifyBearers": cgprsAccPtTotRmtInitModifyBearers,
       "cgprsAccPtSuccRmtInitModifyBearers": cgprsAccPtSuccRmtInitModifyBearers,
       "cgprsAccPtTotNetworkInitUpdateBearers": cgprsAccPtTotNetworkInitUpdateBearers,
       "cgprsAccPtSuccNetworkInitUpdateBearers": cgprsAccPtSuccNetworkInitUpdateBearers,
       "cgprsAccPtTotNetworkInitCreateDedBearers": cgprsAccPtTotNetworkInitCreateDedBearers,
       "cgprsAccPtSuccNetworkInitCreateDedBearers": cgprsAccPtSuccNetworkInitCreateDedBearers,
       "cgprsAccPtTotNetworkInitCreateIPv6DedBearers": cgprsAccPtTotNetworkInitCreateIPv6DedBearers,
       "cgprsAccPtSuccNetworkInitCreateIPv6DedBearers": cgprsAccPtSuccNetworkInitCreateIPv6DedBearers,
       "cgprsAccPtv4v6MsActivatedPdps": cgprsAccPtv4v6MsActivatedPdps,
       "cgprsAccPtv4v6SuccMsActivatedPdps": cgprsAccPtv4v6SuccMsActivatedPdps,
       "cgprsAccPtv4v6MsDeactivatedPdps": cgprsAccPtv4v6MsDeactivatedPdps,
       "cgprsAccPtv4v6SuccMsDeactivatedPdps": cgprsAccPtv4v6SuccMsDeactivatedPdps,
       "cgprsAccPtv4v6ActDedbearerPdps": cgprsAccPtv4v6ActDedbearerPdps,
       "cgprsAccPtv4v6SuccActDedbearerPdps": cgprsAccPtv4v6SuccActDedbearerPdps,
       "cgprsAccPtDhcpProxServDiscover": cgprsAccPtDhcpProxServDiscover,
       "cgprsAccPtDhcpProxServRequest": cgprsAccPtDhcpProxServRequest,
       "cgprsAccPtDhcpProxServDeclines": cgprsAccPtDhcpProxServDeclines,
       "cgprsAccPtDhcpProxServRelease": cgprsAccPtDhcpProxServRelease,
       "cgprsAccPtDhcpProxServOffer": cgprsAccPtDhcpProxServOffer,
       "cgprsAccPtDhcpProxServAcks": cgprsAccPtDhcpProxServAcks,
       "cgprsAccPtDhcpProxServNaks": cgprsAccPtDhcpProxServNaks,
       "cgprsAccPtDhcpProxServInform": cgprsAccPtDhcpProxServInform,
       "cgprsAccPtDhcpProxServUnknowMsg": cgprsAccPtDhcpProxServUnknowMsg,
       "cgprsAccPtDhcpProxServRetryDrops": cgprsAccPtDhcpProxServRetryDrops,
       "cgprsAccPtDhcpProxServErrDrops": cgprsAccPtDhcpProxServErrDrops,
       "cgprsAccPtActiveBearers": cgprsAccPtActiveBearers,
       "cgprsAccPtDhcpProxServTxErrDrops": cgprsAccPtDhcpProxServTxErrDrops,
       "cgprsAccPtDhcpProxServIpAllocErr": cgprsAccPtDhcpProxServIpAllocErr,
       "cgprsAccPtDedBearerDeactivations": cgprsAccPtDedBearerDeactivations,
       "cgprsAccPtDedBearerQosUpdate": cgprsAccPtDedBearerQosUpdate,
       "cgprsAccPtDedBearerSucQosUpdate": cgprsAccPtDedBearerSucQosUpdate,
       "cgprsAccPtDedBearerNoQosUpdate": cgprsAccPtDedBearerNoQosUpdate,
       "cgprsAccPtDedBearerSucNoQosUpdate": cgprsAccPtDedBearerSucNoQosUpdate,
       "cgprsAccPtIpv4v6MsActivatedDynamicPdps": cgprsAccPtIpv4v6MsActivatedDynamicPdps,
       "cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps": cgprsAccPtIpv4v6MsSuccActivatedDynamicPdps,
       "cgprsAccPtFailMsActivatedPdps": cgprsAccPtFailMsActivatedPdps,
       "cgprsAccPtFailPdpUpdate": cgprsAccPtFailPdpUpdate,
       "cgprsAccPtUpdateRspTimeOut": cgprsAccPtUpdateRspTimeOut,
       "cgprsAccPtDhcpv6ProxyStatsTable": cgprsAccPtDhcpv6ProxyStatsTable,
       "cgprsAccPtDhcpv6ProxyStatsEntry": cgprsAccPtDhcpv6ProxyStatsEntry,
       "cgprsAccPtDhcpv6ProxInforeqRcvd": cgprsAccPtDhcpv6ProxInforeqRcvd,
       "cgprsAccPtDhcpv6ProxInforeqRply": cgprsAccPtDhcpv6ProxInforeqRply,
       "cgprsAccPtDhcpv6ProxInforeqLocRply": cgprsAccPtDhcpv6ProxInforeqLocRply,
       "cgprsAccPtDhcpv6ProxIpAllocSuc": cgprsAccPtDhcpv6ProxIpAllocSuc,
       "cgprsAccPtDhcpv6ProxIpAllocFail": cgprsAccPtDhcpv6ProxIpAllocFail,
       "cgprsAccPtDhcpv6ProxIpRelease": cgprsAccPtDhcpv6ProxIpRelease,
       "cgprsAccPtDhcpv6ProxIpRenewFail": cgprsAccPtDhcpv6ProxIpRenewFail,
       "cgprsAccPtDhcpv6ProxUnkwnMsg": cgprsAccPtDhcpv6ProxUnkwnMsg,
       "cgprsAccPtDhcpv6ProxErrs": cgprsAccPtDhcpv6ProxErrs,
       "cgprsAccPtThruputStatsTable": cgprsAccPtThruputStatsTable,
       "cgprsAccPtThruputStatsEntry": cgprsAccPtThruputStatsEntry,
       "cgprsAccPtThruputInterval": cgprsAccPtThruputInterval,
       "cgprsAccPtThruPutLastCollected": cgprsAccPtThruPutLastCollected,
       "cgprsAccPtUpstrByteCount": cgprsAccPtUpstrByteCount,
       "cgprsAccPtDownstrByteCount": cgprsAccPtDownstrByteCount,
       "cgprsAccPtUpstrPktCount": cgprsAccPtUpstrPktCount,
       "cgprsAccPtDownstrPktCount": cgprsAccPtDownstrPktCount,
       "ciscoGprsAccPtNotifInfo": ciscoGprsAccPtNotifInfo,
       "cgprsAccPtMsAddrType": cgprsAccPtMsAddrType,
       "cgprsAccPtMsAllocAddr": cgprsAccPtMsAllocAddr,
       "cgprsAccPtMsNewAddr": cgprsAccPtMsNewAddr,
       "cgprsAccPtMsTpduDstAddr": cgprsAccPtMsTpduDstAddr,
       "cgprsAccPtMIBNotificationPrefix": cgprsAccPtMIBNotificationPrefix,
       "cgprsAccPtMIBNotifications": cgprsAccPtMIBNotifications,
       "cgprsAccPtCfgNotif": cgprsAccPtCfgNotif,
       "cgprsAccPtSecSrcViolNotif": cgprsAccPtSecSrcViolNotif,
       "cgprsAccPtSecDestViolNotif": cgprsAccPtSecDestViolNotif,
       "cgprsAccPtMaintenanceNotif": cgprsAccPtMaintenanceNotif,
       "cgprsAccPtInServiceNotif": cgprsAccPtInServiceNotif,
       "cgprsAccPtConformances": cgprsAccPtConformances,
       "cgprsAccPtMIBCompliances": cgprsAccPtMIBCompliances,
       "cgprsAccPtMIBCompliance": cgprsAccPtMIBCompliance,
       "cgprsAccPtMIBComplianceRev1": cgprsAccPtMIBComplianceRev1,
       "cgprsAccPtMIBComplianceRev2": cgprsAccPtMIBComplianceRev2,
       "cgprsAccPtMIBComplianceRev3": cgprsAccPtMIBComplianceRev3,
       "cgprsAccPtMIBComplianceRev4": cgprsAccPtMIBComplianceRev4,
       "cgprsAccPtMIBComplianceRev5": cgprsAccPtMIBComplianceRev5,
       "cgprsAccPtMIBComplianceRev6": cgprsAccPtMIBComplianceRev6,
       "cgprsAccPtMIBComplianceRev7": cgprsAccPtMIBComplianceRev7,
       "cgprsAccPtMIBComplianceRev8": cgprsAccPtMIBComplianceRev8,
       "cgprsAccPtMIBComplianceRev9": cgprsAccPtMIBComplianceRev9,
       "cgprsAccPtMIBComplianceRev10": cgprsAccPtMIBComplianceRev10,
       "cgprsAccPtMIBComplianceRev11": cgprsAccPtMIBComplianceRev11,
       "cgprsAccPtMIBComplianceRev12": cgprsAccPtMIBComplianceRev12,
       "cgprsAccPtMIBComplianceRev13": cgprsAccPtMIBComplianceRev13,
       "cgprsAccPtMIBComplianceRev14": cgprsAccPtMIBComplianceRev14,
       "cgprsAccPtMIBComplianceRev15": cgprsAccPtMIBComplianceRev15,
       "cgprsAccPtMIBGroups": cgprsAccPtMIBGroups,
       "cgprsAccPtMIBGroup": cgprsAccPtMIBGroup,
       "cgprsAccPtCfgNotifGroup": cgprsAccPtCfgNotifGroup,
       "cgprsAccPtStatisticsGroup": cgprsAccPtStatisticsGroup,
       "cgprsAccPtMIBGroupRev1": cgprsAccPtMIBGroupRev1,
       "cgprsAccPtExtMIBGroup": cgprsAccPtExtMIBGroup,
       "cgprsAccPtMIBNotifGroup": cgprsAccPtMIBNotifGroup,
       "cgprsAccPtExtMIBGroupRev1": cgprsAccPtExtMIBGroupRev1,
       "cgprsAccPtStatisticsGroupRev1": cgprsAccPtStatisticsGroupRev1,
       "cgprsAccPtExtMIBGroupRev2": cgprsAccPtExtMIBGroupRev2,
       "cgprsAccPtExtMIBGroupRev3": cgprsAccPtExtMIBGroupRev3,
       "cgprsAccPtGenServerGroup": cgprsAccPtGenServerGroup,
       "cgprsAccPtImsGroup": cgprsAccPtImsGroup,
       "cgprsAccPtChargingGroup": cgprsAccPtChargingGroup,
       "cgprsAccPtCacGroup": cgprsAccPtCacGroup,
       "cgprsAccPtRouteProbeGroup": cgprsAccPtRouteProbeGroup,
       "cgprsAccPtStatisticsGroupRev2": cgprsAccPtStatisticsGroupRev2,
       "cgprsAccPtThruPutGroup": cgprsAccPtThruPutGroup,
       "cgprsAccPtNotifInfoGroup": cgprsAccPtNotifInfoGroup,
       "cgprsAccPtMIBNotifGroupRev1": cgprsAccPtMIBNotifGroupRev1,
       "cgprsAccPtMIBR60Group": cgprsAccPtMIBR60Group,
       "cgprsAccPtIpv6Group": cgprsAccPtIpv6Group,
       "cgprsAccPtStatisticsGroupRev3": cgprsAccPtStatisticsGroupRev3,
       "cgprsAccPtPcscfGroup": cgprsAccPtPcscfGroup,
       "cgprsAccPtMIBR80Group": cgprsAccPtMIBR80Group,
       "cgprsAccPtStatisticsGroupSup1": cgprsAccPtStatisticsGroupSup1,
       "cgprsAccPtMIBR80GroupSup1": cgprsAccPtMIBR80GroupSup1,
       "cgprsAccPtMIBR90Group": cgprsAccPtMIBR90Group,
       "cgprsAccPtStatisticsGroupSup2": cgprsAccPtStatisticsGroupSup2,
       "cgprsAccPtMIBR92Group": cgprsAccPtMIBR92Group,
       "cgprsAccPtMIBR90GroupRev1": cgprsAccPtMIBR90GroupRev1,
       "cgprsAccPtMIBR100Group": cgprsAccPtMIBR100Group,
       "cgprsAccPtStatisticsGroupSup3": cgprsAccPtStatisticsGroupSup3,
       "cgprsAccPtExtMIBGroupSup1": cgprsAccPtExtMIBGroupSup1,
       "cgprsAccPtIpv6GroupSup1": cgprsAccPtIpv6GroupSup1,
       "cgprsAccPtStatisticsGroupSup4": cgprsAccPtStatisticsGroupSup4,
       "cgprsAccPtDhcpv6ProxyStatsGroup": cgprsAccPtDhcpv6ProxyStatsGroup,
       "cgprsAccPtExtMIBGroupSup2": cgprsAccPtExtMIBGroupSup2,
       "cgprsAccPtStatisticsGroupSup5": cgprsAccPtStatisticsGroupSup5,
       "cgprsAccPtStatisticsGroupSup6": cgprsAccPtStatisticsGroupSup6}
)
