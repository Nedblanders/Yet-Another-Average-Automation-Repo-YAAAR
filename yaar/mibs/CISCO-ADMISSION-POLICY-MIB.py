# SNMP MIB module (CISCO-ADMISSION-POLICY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ADMISSION-POLICY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:16 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 MacAddress,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoAdmissionPolicyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653)
)
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIB.setRevisions(
        ("2008-06-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIB.setLastUpdated("200806110000Z")
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIB.setDescription("This MIB module defines managed objects that facilitate the management of policies upon host(s) admission to a network. The information available through this MIB includes: o Statistics information such as number of total and active sessions. o Session information such as IP and MAC address of host, client type, and session state. o QoS and Security policy applied to host traffic upon host admission to a network. The following terms are used throughout this MIB: QoS (Quality of Service) is the method which attempts to ensure that the network requirements of different applications can be met by giving preferential forwarding treatment to some traffic. ACL (Access Control List) which contains filters used to identify traffic flows with certain characteristics. Downloadable ACL is a set of filters, configured on the RADIUS server which are downloaded during authorization phase of admission features like dot1x, authProxy, etc. SGT (Security Group Tag) is a unique 16 bits value assigned to every security group and used by network devices to enforce network policies. URL: Universal Resource Locator. URL-Redirect ACL is used for URL redirection feature. Any ingress HTTP from the host that matches the ACL content is subjected to redirection to the URL address specified by the URL-Redirect string. URL redirect string is the URL to which HTTP traffic to the host would be redirected.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CapSessionId(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )

    if mibBuilder.loadTexts:
        description = "An octet string describes an unique session identification."


class CapQosPolicy(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "An octet string, preferably in human-readable form, describes a QoS policy."


class CapAclName(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "An octet string, preferably in human-readable form, describes the name of an ACL."


class CapURLString(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention defines the URL string. The Universal Resource Locator (URL). The URL strings are compact string representation for a resource available via internet. This is the address location of the page to load. The string should represent a fully qualifying string with the format 'protocol:/server/page'. In general the string should point to any value that can be saved/loaded. Any limitation for the URL must be defined as part of the description of any object which uses this syntax. The description of any object which uses this syntax must specifically describe the meaning of zero length value."
    if mibBuilder.loadTexts:
        reference = "Uniform Resource Locators. RFC 1738."


class CapPolicyState(TextualConvention, Integer32):
    status = "current"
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
        *(("notApplicable", 1),
          ("success", 2),
          ("failure", 3),
          ("inProgress", 4),
          ("ipWait", 5))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention indicates the current state of a policy applied to host traffic. 'notApplicable' indicates that the policy is not applicable. 'success' indicates that the policy is applied successfully. 'failure' indicates that the policy is failed to apply. 'inProgress' indicates that the policy application is in progress. 'ipWait' indicates that the policy is waiting for IP address assignment. "


# MIB Managed Objects in the order of their OIDs

_CiscoAdmissionPolicyMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoAdmissionPolicyMIBNotifs = _CiscoAdmissionPolicyMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 0)
)
_CiscoAdmissionPolicyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAdmissionPolicyMIBObjects = _CiscoAdmissionPolicyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1)
)
_CapSessions_ObjectIdentity = ObjectIdentity
capSessions = _CapSessions_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1)
)
_CapTotalSessions_Type = Counter32
_CapTotalSessions_Object = MibScalar
capTotalSessions = _CapTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 1),
    _CapTotalSessions_Type()
)
capTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    capTotalSessions.setDescription("This object indicates the total numbers of sessions created in the device since the last system reset.")
_CapActiveSessions_Type = Gauge32
_CapActiveSessions_Object = MibScalar
capActiveSessions = _CapActiveSessions_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 2),
    _CapActiveSessions_Type()
)
capActiveSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capActiveSessions.setStatus("current")
if mibBuilder.loadTexts:
    capActiveSessions.setDescription("This object indicates the currently active sessions in the device.")
_CapSidSessionInfoTable_Object = MibTable
capSidSessionInfoTable = _CapSidSessionInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3)
)
if mibBuilder.loadTexts:
    capSidSessionInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionInfoTable.setDescription("This table lists admission policy sessions based on unique session identifier. An entry is created by the agent when an admission policy session has successfully registered to the system. An entry is deleted by the agent upon de-registration of the admission policy session with system.")
_CapSidSessionInfoEntry_Object = MibTableRow
capSidSessionInfoEntry = _CapSidSessionInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1)
)
capSidSessionInfoEntry.setIndexNames(
    (1, "CISCO-ADMISSION-POLICY-MIB", "capSidSessionIndex"),
)
if mibBuilder.loadTexts:
    capSidSessionInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionInfoEntry.setDescription("Each row contains the management information of a particular active session based on unique session identifier.")
_CapSidSessionIndex_Type = CapSessionId
_CapSidSessionIndex_Object = MibTableColumn
capSidSessionIndex = _CapSidSessionIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1, 1),
    _CapSidSessionIndex_Type()
)
capSidSessionIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    capSidSessionIndex.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionIndex.setDescription("This object uniquely identifies a session.")
_CapSidSessionIfIndex_Type = InterfaceIndex
_CapSidSessionIfIndex_Object = MibTableColumn
capSidSessionIfIndex = _CapSidSessionIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1, 2),
    _CapSidSessionIfIndex_Type()
)
capSidSessionIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidSessionIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionIfIndex.setDescription("This object indicates the ifIndex value of the interface on which the session is established.")
_CapSidSessionMacAddress_Type = MacAddress
_CapSidSessionMacAddress_Object = MibTableColumn
capSidSessionMacAddress = _CapSidSessionMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1, 3),
    _CapSidSessionMacAddress_Type()
)
capSidSessionMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidSessionMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionMacAddress.setDescription("This object indicates the MAC address of the host.")
_CapSidSessionAddressType_Type = InetAddressType
_CapSidSessionAddressType_Object = MibTableColumn
capSidSessionAddressType = _CapSidSessionAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1, 4),
    _CapSidSessionAddressType_Type()
)
capSidSessionAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidSessionAddressType.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionAddressType.setDescription("This object indicates the type of Internet address assigned for the host.")
_CapSidSessionAddress_Type = InetAddress
_CapSidSessionAddress_Object = MibTableColumn
capSidSessionAddress = _CapSidSessionAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1, 5),
    _CapSidSessionAddress_Type()
)
capSidSessionAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidSessionAddress.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionAddress.setDescription("This object indicates the Internet address assigned for the host. The type of this address is determined by the value of capSidSessionAddressType object.")


class _CapSidSessionFeatureType_Type(Bits):
    """Custom type capSidSessionFeatureType based on Bits"""
    namedValues = NamedValues(
        *(("dot1x", 0),
          ("mab", 1),
          ("eou", 2),
          ("authProxy", 3))
    )

_CapSidSessionFeatureType_Type.__name__ = "Bits"
_CapSidSessionFeatureType_Object = MibTableColumn
capSidSessionFeatureType = _CapSidSessionFeatureType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 3, 1, 6),
    _CapSidSessionFeatureType_Type()
)
capSidSessionFeatureType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidSessionFeatureType.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionFeatureType.setDescription("This object indicates the admission features associated with the session. 'dot1x' indicates that the admission feature is 802.1x feature. 'mab' indicates that the admission feature is Mac Authentication Bypass feature. 'eou' indicates that the admission feature is Extensible Authentication Protocol over UDP feature. 'authProxy' indicates that the admission feature is Authentication Proxy feature.")
_CapSidSessionPolicyTable_Object = MibTable
capSidSessionPolicyTable = _CapSidSessionPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4)
)
if mibBuilder.loadTexts:
    capSidSessionPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionPolicyTable.setDescription("This table lists the policies that will be enforced per session per admission feature. The session in this table should have a corresponding entry in capSidSessionInfoTable.")
_CapSidSessionPolicyEntry_Object = MibTableRow
capSidSessionPolicyEntry = _CapSidSessionPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1)
)
capSidSessionPolicyEntry.setIndexNames(
    (0, "CISCO-ADMISSION-POLICY-MIB", "capSidSessionIndex"),
    (0, "CISCO-ADMISSION-POLICY-MIB", "capSidSessionPolicyIndex"),
)
if mibBuilder.loadTexts:
    capSidSessionPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionPolicyEntry.setDescription("Each row contains the management information of a particular admission feature of a session.")


class _CapSidSessionPolicyIndex_Type(Integer32):
    """Custom type capSidSessionPolicyIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("dot1x", 1),
          ("mab", 2),
          ("eou", 3),
          ("authProxy", 4))
    )


_CapSidSessionPolicyIndex_Type.__name__ = "Integer32"
_CapSidSessionPolicyIndex_Object = MibTableColumn
capSidSessionPolicyIndex = _CapSidSessionPolicyIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 1),
    _CapSidSessionPolicyIndex_Type()
)
capSidSessionPolicyIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    capSidSessionPolicyIndex.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionPolicyIndex.setDescription("This object indicates the admission feature which a host is subjected to in a session. 'dot1x' indicates that the admission feature is 802.1x feature. 'mab' indicates that the admission feature is Mac Authentication Bypass feature. 'eou' indicates that the admission feature is Extensible Authentication Protocol over UDP feature. 'authProxy' indicates that the admission feature is Authentication Proxy feature.")
_CapSidIngressQosPolicy_Type = CapQosPolicy
_CapSidIngressQosPolicy_Object = MibTableColumn
capSidIngressQosPolicy = _CapSidIngressQosPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 2),
    _CapSidIngressQosPolicy_Type()
)
capSidIngressQosPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidIngressQosPolicy.setStatus("current")
if mibBuilder.loadTexts:
    capSidIngressQosPolicy.setDescription("This object indicates the name of an existing QoS policy which will be applied to incoming traffic in this session. An empty string indicates that no such policy is applied.")
_CapSidIngressQosPolicyState_Type = CapPolicyState
_CapSidIngressQosPolicyState_Object = MibTableColumn
capSidIngressQosPolicyState = _CapSidIngressQosPolicyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 3),
    _CapSidIngressQosPolicyState_Type()
)
capSidIngressQosPolicyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidIngressQosPolicyState.setStatus("current")
if mibBuilder.loadTexts:
    capSidIngressQosPolicyState.setDescription("This object indicates the current state of the QoS policy which will be applied to incoming traffic in this session.")
_CapSidEgressQosPolicy_Type = CapQosPolicy
_CapSidEgressQosPolicy_Object = MibTableColumn
capSidEgressQosPolicy = _CapSidEgressQosPolicy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 4),
    _CapSidEgressQosPolicy_Type()
)
capSidEgressQosPolicy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidEgressQosPolicy.setStatus("current")
if mibBuilder.loadTexts:
    capSidEgressQosPolicy.setDescription("This object indicates the name of an existing QoS policy which will be applied to outgoing traffic in this session. An empty string indicates that no such policy is applied.")
_CapSidEgressQosPolicyState_Type = CapPolicyState
_CapSidEgressQosPolicyState_Object = MibTableColumn
capSidEgressQosPolicyState = _CapSidEgressQosPolicyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 5),
    _CapSidEgressQosPolicyState_Type()
)
capSidEgressQosPolicyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidEgressQosPolicyState.setStatus("current")
if mibBuilder.loadTexts:
    capSidEgressQosPolicyState.setDescription("This object indicates the current state of the QoS policy which will be applied to outgoing traffic in this session.")
_CapSidDownloadableAclName_Type = CapAclName
_CapSidDownloadableAclName_Object = MibTableColumn
capSidDownloadableAclName = _CapSidDownloadableAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 6),
    _CapSidDownloadableAclName_Type()
)
capSidDownloadableAclName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidDownloadableAclName.setStatus("current")
if mibBuilder.loadTexts:
    capSidDownloadableAclName.setDescription("This object indicates the name of a Downloadable ACL which will be applied to the host traffic. An empty string indicates that no such ACL is applied.")
_CapSidDownloadableAclState_Type = CapPolicyState
_CapSidDownloadableAclState_Object = MibTableColumn
capSidDownloadableAclState = _CapSidDownloadableAclState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 7),
    _CapSidDownloadableAclState_Type()
)
capSidDownloadableAclState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidDownloadableAclState.setStatus("current")
if mibBuilder.loadTexts:
    capSidDownloadableAclState.setDescription("This object indicates the state of this session downloadable ACL policy.")
_CapSidUrlRedirectAclName_Type = CapAclName
_CapSidUrlRedirectAclName_Object = MibTableColumn
capSidUrlRedirectAclName = _CapSidUrlRedirectAclName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 8),
    _CapSidUrlRedirectAclName_Type()
)
capSidUrlRedirectAclName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidUrlRedirectAclName.setStatus("current")
if mibBuilder.loadTexts:
    capSidUrlRedirectAclName.setDescription("This object indicates the ACL name that redirected traffic from the host will be subjected to. An empty string indicates that no such ACL is applied.")
_CapSidUrlRedirectAclState_Type = CapPolicyState
_CapSidUrlRedirectAclState_Object = MibTableColumn
capSidUrlRedirectAclState = _CapSidUrlRedirectAclState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 9),
    _CapSidUrlRedirectAclState_Type()
)
capSidUrlRedirectAclState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidUrlRedirectAclState.setStatus("current")
if mibBuilder.loadTexts:
    capSidUrlRedirectAclState.setDescription("This object indicates the state of this session URL-Redirect ACL policy.")
_CapSidRedirectUrlString_Type = CapURLString
_CapSidRedirectUrlString_Object = MibTableColumn
capSidRedirectUrlString = _CapSidRedirectUrlString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 10),
    _CapSidRedirectUrlString_Type()
)
capSidRedirectUrlString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidRedirectUrlString.setStatus("current")
if mibBuilder.loadTexts:
    capSidRedirectUrlString.setDescription("This object indicates the URL that traffic from the host will be redirected to. An empty string indicates that no such URL is applied.")
_CapSidRedirectUrlStringState_Type = CapPolicyState
_CapSidRedirectUrlStringState_Object = MibTableColumn
capSidRedirectUrlStringState = _CapSidRedirectUrlStringState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 11),
    _CapSidRedirectUrlStringState_Type()
)
capSidRedirectUrlStringState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidRedirectUrlStringState.setStatus("current")
if mibBuilder.loadTexts:
    capSidRedirectUrlStringState.setDescription("This object indicates the state of this session URL-Redirect string policy.")


class _CapSidSecurityGroupTag_Type(Integer32):
    """Custom type capSidSecurityGroupTag based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 65535),
    )


_CapSidSecurityGroupTag_Type.__name__ = "Integer32"
_CapSidSecurityGroupTag_Object = MibTableColumn
capSidSecurityGroupTag = _CapSidSecurityGroupTag_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 1, 1, 4, 1, 12),
    _CapSidSecurityGroupTag_Type()
)
capSidSecurityGroupTag.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    capSidSecurityGroupTag.setStatus("current")
if mibBuilder.loadTexts:
    capSidSecurityGroupTag.setDescription("This object indicates the SGT value assigned to the host that initiated this session. Value of -1 indicates that there is no SGT value assigned.")
_CiscoAdmissionPolicyMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAdmissionPolicyMIBConformance = _CiscoAdmissionPolicyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2)
)
_CiscoAdmissionPolicyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAdmissionPolicyMIBCompliances = _CiscoAdmissionPolicyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2, 1)
)
_CiscoAdmissionPolicyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAdmissionPolicyMIBGroups = _CiscoAdmissionPolicyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2, 2)
)

# Managed Objects groups

capSessionStatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2, 2, 1)
)
capSessionStatisticsGroup.setObjects(
      *(("CISCO-ADMISSION-POLICY-MIB", "capTotalSessions"),
        ("CISCO-ADMISSION-POLICY-MIB", "capActiveSessions"))
)
if mibBuilder.loadTexts:
    capSessionStatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    capSessionStatisticsGroup.setDescription("A collection of object which provides session statistics information in the device.")

capSidSessionInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2, 2, 2)
)
capSidSessionInfoGroup.setObjects(
      *(("CISCO-ADMISSION-POLICY-MIB", "capSidSessionAddressType"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSessionAddress"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSessionIfIndex"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSessionMacAddress"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSessionFeatureType"))
)
if mibBuilder.loadTexts:
    capSidSessionInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionInfoGroup.setDescription("A collection of objects which provides managed information of a session based on unique session identifier.")

capSidSessionPolicyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2, 2, 3)
)
capSidSessionPolicyGroup.setObjects(
      *(("CISCO-ADMISSION-POLICY-MIB", "capSidIngressQosPolicy"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidIngressQosPolicyState"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidEgressQosPolicy"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidEgressQosPolicyState"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidDownloadableAclName"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidDownloadableAclState"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidRedirectUrlString"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidRedirectUrlStringState"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidUrlRedirectAclName"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidUrlRedirectAclState"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSecurityGroupTag"))
)
if mibBuilder.loadTexts:
    capSidSessionPolicyGroup.setStatus("current")
if mibBuilder.loadTexts:
    capSidSessionPolicyGroup.setDescription("A collection of objects which provides policy information in a session based on unique session identifier.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAdmissionPolicyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 653, 2, 1, 1)
)
ciscoAdmissionPolicyMIBCompliance.setObjects(
      *(("CISCO-ADMISSION-POLICY-MIB", "capSessionStatisticsGroup"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSessionPolicyGroup"),
        ("CISCO-ADMISSION-POLICY-MIB", "capSidSessionInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAdmissionPolicyMIBCompliance.setDescription("The compliance statement for the CISCO-ADMISSION-POLICY-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ADMISSION-POLICY-MIB",
    **{"CapSessionId": CapSessionId,
       "CapQosPolicy": CapQosPolicy,
       "CapAclName": CapAclName,
       "CapURLString": CapURLString,
       "CapPolicyState": CapPolicyState,
       "ciscoAdmissionPolicyMIB": ciscoAdmissionPolicyMIB,
       "ciscoAdmissionPolicyMIBNotifs": ciscoAdmissionPolicyMIBNotifs,
       "ciscoAdmissionPolicyMIBObjects": ciscoAdmissionPolicyMIBObjects,
       "capSessions": capSessions,
       "capTotalSessions": capTotalSessions,
       "capActiveSessions": capActiveSessions,
       "capSidSessionInfoTable": capSidSessionInfoTable,
       "capSidSessionInfoEntry": capSidSessionInfoEntry,
       "capSidSessionIndex": capSidSessionIndex,
       "capSidSessionIfIndex": capSidSessionIfIndex,
       "capSidSessionMacAddress": capSidSessionMacAddress,
       "capSidSessionAddressType": capSidSessionAddressType,
       "capSidSessionAddress": capSidSessionAddress,
       "capSidSessionFeatureType": capSidSessionFeatureType,
       "capSidSessionPolicyTable": capSidSessionPolicyTable,
       "capSidSessionPolicyEntry": capSidSessionPolicyEntry,
       "capSidSessionPolicyIndex": capSidSessionPolicyIndex,
       "capSidIngressQosPolicy": capSidIngressQosPolicy,
       "capSidIngressQosPolicyState": capSidIngressQosPolicyState,
       "capSidEgressQosPolicy": capSidEgressQosPolicy,
       "capSidEgressQosPolicyState": capSidEgressQosPolicyState,
       "capSidDownloadableAclName": capSidDownloadableAclName,
       "capSidDownloadableAclState": capSidDownloadableAclState,
       "capSidUrlRedirectAclName": capSidUrlRedirectAclName,
       "capSidUrlRedirectAclState": capSidUrlRedirectAclState,
       "capSidRedirectUrlString": capSidRedirectUrlString,
       "capSidRedirectUrlStringState": capSidRedirectUrlStringState,
       "capSidSecurityGroupTag": capSidSecurityGroupTag,
       "ciscoAdmissionPolicyMIBConformance": ciscoAdmissionPolicyMIBConformance,
       "ciscoAdmissionPolicyMIBCompliances": ciscoAdmissionPolicyMIBCompliances,
       "ciscoAdmissionPolicyMIBCompliance": ciscoAdmissionPolicyMIBCompliance,
       "ciscoAdmissionPolicyMIBGroups": ciscoAdmissionPolicyMIBGroups,
       "capSessionStatisticsGroup": capSessionStatisticsGroup,
       "capSidSessionInfoGroup": capSidSessionInfoGroup,
       "capSidSessionPolicyGroup": capSidSessionPolicyGroup}
)
