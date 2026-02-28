# SNMP MIB module (CISCO-SLB-HEALTH-MON-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SLB-HEALTH-MON-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:51 2026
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

(SlbFunctionNameString,
 SlbUrlString,
 cslbxServerProbes) = mibBuilder.importSymbols(
    "CISCO-SLB-EXT-MIB",
    "SlbFunctionNameString",
    "SlbUrlString",
    "cslbxServerProbes")

(SlbServerString,
 slbEntity,
 slbServerFarmName) = mibBuilder.importSymbols(
    "CISCO-SLB-MIB",
    "SlbServerString",
    "slbEntity",
    "slbServerFarmName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(CiscoPort,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPort")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TruthValue")


# MODULE-IDENTITY

ciscoSlbHealthMonMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508)
)
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIB.setRevisions(
        ("2008-06-26 00:00",
         "2008-03-11 00:00",
         "2006-11-14 00:00",
         "2006-01-18 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIB.setLastUpdated("200806260000Z")
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-slb@cisco.com")
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIB.setDescription("An extension to the CISCO-SLB-EXT-MIB for SLB health monitoring probes. SLB: Server Load Balancing. Server load balancing provides for the balancing of packets and connections arriving at the SLB device across a number of other devices, such as real servers, firewalls, or caches. A system containing an SLB device typically exhibits higher performance, scalability, and reliability than any of the devices being load balanced. An SLB device determines how to handle incoming frames and connections according to the contents of incoming data and various configuration options. In determining how to handle incoming data, an SLB device may examine the data at any OSI layer, including Layer 7. This MIB includes information on the health monitoring probes that can be used for monitoring the health of real servers. Health checking provides the ability of the content switch to detect if a server is available for load balancing. Health probes used for health checking allow testing various application level functionality. The active probes are sent at regular intervals and the lack of a response can lead to a specific server or and entire group of servers being declared as not available. Following probes are based on TCP: http, https, smtp, telnet, ftp, tcp, script, ldap, tacacs, sip, echo, finger. Following probes are based on UDP: tftp, udp, sip, echo,. Acronyms and terms: SLB Server Load Balancing VIP Virtual Server IP address NAT Network Address Translation SF Serverfarm FT Fault Tolerance SSL Secure Sockets Layer TLS Transport Layer Security Server Farm : Contains cluster of Real Server Real Server : Real Servers are physical devices assigned to a server farm. Real servers provide services that are load balanced. Health Probe : The mechanisms to monitor the health of real servers or rservers. Virtual IP : The IP through which the real server is reached during load balancing. Probe Instance : An instance of the probe identified by cslbxProbeName. A probe instance is created for every probe association. For example: When a probe is associated with a real server a probe instance is created for that probe. Probe Port : This mechanism introduces the capability Inheritance for the probe instance to inherit the virtual ip address port or the the real server port (identified by cshMonServerfarmRealServerPort) when the probe port (identified by cslbxProbePort) is not configured. The precedence of inheritance is as follows 1. Probe's configured port 2. Real server port 3. Virtual ip address port 4. Probes default port identified by cslbxProbePort. Examples: Scenario 1: Probe's configured port = 100 Real server port = 200 Virtual ip address port = 300 Probe's default port = 80 Inherited port of the probe instance = 100 Scenario 2: Probe's configured port = not configured Real server port = 200 Virtual ip address port = 300 Probe's default port = 80 Inherited port of the probe instance = 200 Scenario 3: Probe's configured port = not configured Real server port = not configured Virtual ip address port = 300 Probe's default port = 80 Inherited port of the probe instance = 300 Scenario 4: Probe's configured port = not configured Real server port = not configured Virtual ip address port = not configured Probe's default port = 80 Inherited port of the probe instance = 80 Scenario 5: There can be scenarios wherein there may be multiple inherited ports for a probe instance. There are configurations where multiple virtual ip addresses with different ports share the same probe instance and the probe has no configured port or real server port attached. In that case the shared probe instance has multiple inherited ports. A typical scenario might be Probe's configured port = not configured Real server port = not configured Ports of the virtual ip addresses which shares the probe instance = 300,400 Probe's default port = 80 Inherited port of the probe instance = 300,400")


# Types definitions


# TEXTUAL-CONVENTIONS



class SlbProbeType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22)
        )
    )
    namedValues = NamedValues(
        *(("icmpProbe", 1),
          ("tcpProbe", 2),
          ("dnsProbe", 3),
          ("httpProbe", 4),
          ("ftpProbe", 5),
          ("telnetProbe", 6),
          ("smtpProbe", 7),
          ("scriptedProbe", 8),
          ("undefined", 9),
          ("udpProbe", 10),
          ("httpsProbe", 11),
          ("ldapProbe", 12),
          ("popProbe", 13),
          ("imapProbe", 14),
          ("radiusProbe", 15),
          ("tacacsProbe", 16),
          ("sipProbe", 17),
          ("tftpProbe", 18),
          ("fingerProbe", 19),
          ("echoProbe", 20),
          ("rtspProbe", 21),
          ("snmpProbe", 22))
    )

    if mibBuilder.loadTexts:
        description = "The probe type for probing the health of a server. 'icmpProbe' : Probe server by sending ICMP echo requests. 'tcpProbe' : Probe server by opening TCP connections. TCP probe establishes and removes connections. 'dnsProbe' : Probe server by sending DNS queries. A DNS probe sends a domain name resolve request to the real server and verifies the returned IP address. 'httpProbe' : Probe server by sending HTTP requests. An HTTP probe establishes and HTTP connection to a real server and then sends an HTTP request and verifies the response. 'ftpProbe' : Probe server by opening FTP connections. An FTP probe establishes a connection to the real server and verifies that a greeting from the application was received. 'telnetProbe' : Probe server by opening Telnet connections. A Telnet probe establishes a connection to the real server and verifies that a greeting from the application was received. 'smtpProbe' : Probe server by opening SMTP connections. An SMTP probe establishes a connection to the real server and verifies that a greeting from the application was received. 'scriptedProbe' : Probe server by executable script. 'undefined' : New probe type not yet defined. 'udpProbe' : Probe server by opening UDP ports. 'httpsProbe' : Probe server by sending HTTPS requests. 'ldapProbe' : Probe server by connecting to LDAP server. 'popProbe' : Probe server by initiating POP/POP3 session. 'imapProbe' : Probe server by initiating IMAP session. 'radiusProbe' : Probe server by connecting to RADIUS server. 'tacacsProbe' : Probe server by connecting to TACACS server. 'sipProbe' : Probe server by sending SIP Commands. 'tftpProbe' : Probe server by sending tftp requests. 'fingerProbe' : Probe server by sending the command and waiting for the response. 'echoProbe' : Probe server by sending the data and response back. 'rtspProbe' : Probe server by sending the RTSP requests. 'snmpProbe' : Probe server by sending the SNMP requests."


class CiscoProbeHealthMonState(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("invalid", 2),
          ("init", 3),
          ("active", 4),
          ("failed", 5),
          ("disabled", 6))
    )

    if mibBuilder.loadTexts:
        description = "The health monitor state of the probe for a server. The possible values are : 'other' : The health monitor state of the probe when none of the other values apply. 'invalid' : Server is not being monitored. Although user has tried to associate the probe to the server, but due to some internal problem it is actually not associated. 'init' : server is configured but not tested. 'active' : server is active. All expected responses received. 'failed' : probe has failed as expected responses have failed beyond acceptable limits. 'disabled' : probe disabled due to server being outofservice or no valid ip address configured to server."


class CiscoProbeInheritedPortType(TextualConvention, Integer32):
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
        *(("other", 1),
          ("probe", 2),
          ("real", 3),
          ("vip", 4),
          ("default", 5))
    )

    if mibBuilder.loadTexts:
        description = "The type of the inheritance for the probe port. The possible values are : 'other' : The inherited port when none of the other values apply. 'probe' : The inherited port is the probe's configured port. 'real' : The inherited port is the port of the real server to which the probe is associated. 'vip' : The inherited port is the port of the virtual ip address. 'default' : The inherited port is the probe's default port."


# MIB Managed Objects in the order of their OIDs

_CslbxProbeCfgTable_Object = MibTable
cslbxProbeCfgTable = _CslbxProbeCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cslbxProbeCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeCfgTable.setDescription("The probing function monitors the health of real servers. The SLB device actively probes real servers to determine if they are healthy. This table is for configuring the parameters of probes.")
_CslbxProbeCfgEntry_Object = MibTableRow
cslbxProbeCfgEntry = _CslbxProbeCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1)
)
cslbxProbeCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
)
if mibBuilder.loadTexts:
    cslbxProbeCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeCfgEntry.setDescription("This entry provides the basic configuration of a probe of a particular name, served by a particular SLB entity. This entry may be of any probe type.")
_CslbxProbeName_Type = SlbServerString
_CslbxProbeName_Object = MibTableColumn
cslbxProbeName = _CslbxProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 1),
    _CslbxProbeName_Type()
)
cslbxProbeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeName.setDescription("The name of the probe.")
_CslbxProbeType_Type = SlbProbeType
_CslbxProbeType_Object = MibTableColumn
cslbxProbeType = _CslbxProbeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 2),
    _CslbxProbeType_Type()
)
cslbxProbeType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeType.setDescription("The type of probe.")


class _CslbxProbeInterval_Type(TimeInterval):
    """Custom type cslbxProbeInterval based on TimeInterval"""
    defaultValue = 12000


_CslbxProbeInterval_Type.__name__ = "TimeInterval"
_CslbxProbeInterval_Object = MibTableColumn
cslbxProbeInterval = _CslbxProbeInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 3),
    _CslbxProbeInterval_Type()
)
cslbxProbeInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeInterval.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxProbeInterval.setDescription("Time between health checks. It is from the end of previous check to the beginning of the next check.")


class _CslbxProbeRetries_Type(Unsigned32):
    """Custom type cslbxProbeRetries based on Unsigned32"""
    defaultValue = 3


_CslbxProbeRetries_Type.__name__ = "Unsigned32"
_CslbxProbeRetries_Object = MibTableColumn
cslbxProbeRetries = _CslbxProbeRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 4),
    _CslbxProbeRetries_Type()
)
cslbxProbeRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeRetries.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeRetries.setDescription("The number of consecutive retries without a successful probe before marking the real server as 'failed'.")


class _CslbxProbeFailedInterval_Type(TimeInterval):
    """Custom type cslbxProbeFailedInterval based on TimeInterval"""
    defaultValue = 30000


_CslbxProbeFailedInterval_Type.__name__ = "TimeInterval"
_CslbxProbeFailedInterval_Object = MibTableColumn
cslbxProbeFailedInterval = _CslbxProbeFailedInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 5),
    _CslbxProbeFailedInterval_Type()
)
cslbxProbeFailedInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeFailedInterval.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeFailedInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxProbeFailedInterval.setDescription("Time before retrying a 'failed' real server to see if it has recovered yet.")


class _CslbxProbeReceiveTimeout_Type(TimeInterval):
    """Custom type cslbxProbeReceiveTimeout based on TimeInterval"""
    defaultValue = 1000


_CslbxProbeReceiveTimeout_Type.__name__ = "TimeInterval"
_CslbxProbeReceiveTimeout_Object = MibTableColumn
cslbxProbeReceiveTimeout = _CslbxProbeReceiveTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 6),
    _CslbxProbeReceiveTimeout_Type()
)
cslbxProbeReceiveTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeReceiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeReceiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxProbeReceiveTimeout.setDescription("Maximum time to wait for a reply from a real server before considering this probe attempt to have failed.")


class _CslbxProbeTcpOpenTimeout_Type(TimeInterval):
    """Custom type cslbxProbeTcpOpenTimeout based on TimeInterval"""
    defaultValue = 1000


_CslbxProbeTcpOpenTimeout_Type.__name__ = "TimeInterval"
_CslbxProbeTcpOpenTimeout_Object = MibTableColumn
cslbxProbeTcpOpenTimeout = _CslbxProbeTcpOpenTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 7),
    _CslbxProbeTcpOpenTimeout_Type()
)
cslbxProbeTcpOpenTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeTcpOpenTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeTcpOpenTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cslbxProbeTcpOpenTimeout.setDescription("Maximum time to wait for a TCP SYN/ACK frame from the real server. This entry is only valid for probes employing TCP, such as SMTP and HTTP probes.")


class _CslbxProbeAlternateDestAddrType_Type(InetAddressType):
    """Custom type cslbxProbeAlternateDestAddrType based on InetAddressType"""
    defaultValue = 1


_CslbxProbeAlternateDestAddrType_Type.__name__ = "InetAddressType"
_CslbxProbeAlternateDestAddrType_Object = MibTableColumn
cslbxProbeAlternateDestAddrType = _CslbxProbeAlternateDestAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 8),
    _CslbxProbeAlternateDestAddrType_Type()
)
cslbxProbeAlternateDestAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeAlternateDestAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeAlternateDestAddrType.setDescription("The type of address stored in cslbxProbeAlternateDestAddr.")


class _CslbxProbeAlternateDestAddr_Type(InetAddress):
    """Custom type cslbxProbeAlternateDestAddr based on InetAddress"""
    defaultHexValue = ""

    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 20),
    )


_CslbxProbeAlternateDestAddr_Type.__name__ = "InetAddress"
_CslbxProbeAlternateDestAddr_Object = MibTableColumn
cslbxProbeAlternateDestAddr = _CslbxProbeAlternateDestAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 9),
    _CslbxProbeAlternateDestAddr_Type()
)
cslbxProbeAlternateDestAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeAlternateDestAddr.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeAlternateDestAddr.setDescription("The alternative destination IP address to be used with the probing packet. Probe frames are normally sent to a real server IP address. If the setting is not '0.0.0.0', probe frames are sent to the IP address given by this object. This entry is only valid with the following probes(cslbxProbeType value): icmpProbe, tcpProbe, dnsProbe, httpProbe, ftpProbe, telnetProbe, smtpProbe udpProbe, httpsProbe, ldapProbe, popProbe, imapProbe, radiusProbe, tacacsProbe, sipProbe, tftpProbe, fingerProbe, echoProbe.")
_CslbxProbeDnsDomainName_Type = SnmpAdminString
_CslbxProbeDnsDomainName_Object = MibTableColumn
cslbxProbeDnsDomainName = _CslbxProbeDnsDomainName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 10),
    _CslbxProbeDnsDomainName_Type()
)
cslbxProbeDnsDomainName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeDnsDomainName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeDnsDomainName.setDescription("The domain name string use with the DNS probe. (Only applicable to DNS probes.)")


class _CslbxProbeHttpRequestMethod_Type(SnmpAdminString):
    """Custom type cslbxProbeHttpRequestMethod based on SnmpAdminString"""
    defaultValue = OctetString("get")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CslbxProbeHttpRequestMethod_Type.__name__ = "SnmpAdminString"
_CslbxProbeHttpRequestMethod_Object = MibTableColumn
cslbxProbeHttpRequestMethod = _CslbxProbeHttpRequestMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 11),
    _CslbxProbeHttpRequestMethod_Type()
)
cslbxProbeHttpRequestMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeHttpRequestMethod.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHttpRequestMethod.setReference("RFC 2616 Hypertext Transfer Protocol -- HTTP/1.1 Section 5.1.1.")
if mibBuilder.loadTexts:
    cslbxProbeHttpRequestMethod.setDescription("The request method type string to be used in the HTTP probe packets. (Only applicable to HTTP probes.)")


class _CslbxProbeHttpRequestUrl_Type(SlbUrlString):
    """Custom type cslbxProbeHttpRequestUrl based on SlbUrlString"""
    defaultValue = OctetString("")


_CslbxProbeHttpRequestUrl_Type.__name__ = "SlbUrlString"
_CslbxProbeHttpRequestUrl_Object = MibTableColumn
cslbxProbeHttpRequestUrl = _CslbxProbeHttpRequestUrl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 12),
    _CslbxProbeHttpRequestUrl_Type()
)
cslbxProbeHttpRequestUrl.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeHttpRequestUrl.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHttpRequestUrl.setDescription("The URI string in the HTTP request of HTTP probe packets. (Only applicable to HTTP probes.)")
_CslbxProbeRowStatus_Type = RowStatus
_CslbxProbeRowStatus_Object = MibTableColumn
cslbxProbeRowStatus = _CslbxProbeRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 13),
    _CslbxProbeRowStatus_Type()
)
cslbxProbeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeRowStatus.setDescription("The row status is used by a management station to create or delete the row entry in cslbxProbeCfgTable following the RowStatus textual convention.")


class _CslbxProbeScriptName_Type(SlbFunctionNameString):
    """Custom type cslbxProbeScriptName based on SlbFunctionNameString"""
    defaultHexValue = ""


_CslbxProbeScriptName_Type.__name__ = "SlbFunctionNameString"
_CslbxProbeScriptName_Object = MibTableColumn
cslbxProbeScriptName = _CslbxProbeScriptName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 14),
    _CslbxProbeScriptName_Type()
)
cslbxProbeScriptName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeScriptName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeScriptName.setDescription("The name of the function to be executed. (Only applicable to scriptedProbe type.)")


class _CslbxProbeScriptArguments_Type(SnmpAdminString):
    """Custom type cslbxProbeScriptArguments based on SnmpAdminString"""
    defaultHexValue = ""


_CslbxProbeScriptArguments_Type.__name__ = "SnmpAdminString"
_CslbxProbeScriptArguments_Object = MibTableColumn
cslbxProbeScriptArguments = _CslbxProbeScriptArguments_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 15),
    _CslbxProbeScriptArguments_Type()
)
cslbxProbeScriptArguments.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeScriptArguments.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeScriptArguments.setDescription("The argument parameters passed into the executable script. (Only applicable to scriptedProbe type.)")


class _CslbxProbePort_Type(CiscoPort):
    """Custom type cslbxProbePort based on CiscoPort"""
    defaultValue = 0


_CslbxProbePort_Type.__name__ = "CiscoPort"
_CslbxProbePort_Object = MibTableColumn
cslbxProbePort = _CslbxProbePort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 16),
    _CslbxProbePort_Type()
)
cslbxProbePort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbePort.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbePort.setDescription("The port number to be used by the probe. The value of zero indicates the probe will use the default port number. The default port number can be 0 or the default port of that particular probe. This object is not applicable when cslbxProbeType is 'icmpProbe'.")


class _CslbxProbeDescription_Type(SnmpAdminString):
    """Custom type cslbxProbeDescription based on SnmpAdminString"""
    defaultValue = OctetString("")


_CslbxProbeDescription_Type.__name__ = "SnmpAdminString"
_CslbxProbeDescription_Object = MibTableColumn
cslbxProbeDescription = _CslbxProbeDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 17),
    _CslbxProbeDescription_Type()
)
cslbxProbeDescription.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeDescription.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeDescription.setDescription("This object is used for configuring the description of the probe.")


class _CslbxProbeRouteMethod_Type(Integer32):
    """Custom type cslbxProbeRouteMethod based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("transparent", 2),
          ("routingTable", 3))
    )


_CslbxProbeRouteMethod_Type.__name__ = "Integer32"
_CslbxProbeRouteMethod_Object = MibTableColumn
cslbxProbeRouteMethod = _CslbxProbeRouteMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 18),
    _CslbxProbeRouteMethod_Type()
)
cslbxProbeRouteMethod.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeRouteMethod.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeRouteMethod.setDescription("This object specifies whether the probe destined to IP address specified in cslbxProbeAlternateDestAddr be routed using internal routing table or forced to use the known mac-address of the real-server/gateway that probe is associated with. The value 'routingTable' specifies that address be routed using internal routing table. The value 'transparent' specifies that the probe destined to cslbxProbeAlternateDestAddr is routed using the ip address of the real server or gateway this probe is associated with. This object is applicable only if cslbxProbeAlternateDestAddr is configured.")


class _CslbxProbeProtocolType_Type(Integer32):
    """Custom type cslbxProbeProtocolType based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("tcp", 2),
          ("udp", 3))
    )


_CslbxProbeProtocolType_Type.__name__ = "Integer32"
_CslbxProbeProtocolType_Object = MibTableColumn
cslbxProbeProtocolType = _CslbxProbeProtocolType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 19),
    _CslbxProbeProtocolType_Type()
)
cslbxProbeProtocolType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeProtocolType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeProtocolType.setDescription("This object is used for configuring the transport layer protocol to send probe messages. The possible value(s) are : other: values other than mentioned below. This value can not be written. tcp : TCP is used as transport layer protocol. udp : UDP is used as transport layer protocol. This object can be set for the entries with following values of cslbxProbeType: sipProbe, echoProbe For other probes, this object can not be written and the value of this object is based on the cslbxProbeType.")
_CslbxProbePassCount_Type = Unsigned32
_CslbxProbePassCount_Object = MibTableColumn
cslbxProbePassCount = _CslbxProbePassCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 20),
    _CslbxProbePassCount_Type()
)
cslbxProbePassCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbePassCount.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbePassCount.setDescription("This object specifies the number of successful probe responses that should be received before declaring a failed real server as pass. This object is used in conjunction with 'cslbxProbeFailedInterval'.")


class _CslbxProbePriority_Type(Unsigned32):
    """Custom type cslbxProbePriority based on Unsigned32"""
    defaultValue = 2

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CslbxProbePriority_Type.__name__ = "Unsigned32"
_CslbxProbePriority_Object = MibTableColumn
cslbxProbePriority = _CslbxProbePriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 21),
    _CslbxProbePriority_Type()
)
cslbxProbePriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbePriority.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbePriority.setDescription("This object represents the probe priority. The priority value is in the decreasing order of the actual priority, i.e., lower the value higher the priority. Probes associated with critical services can be configured with highest priority such that the results of these probes can be used to trigger a state change in configuration.")
_CslbxProbeUserName_Type = SnmpAdminString
_CslbxProbeUserName_Object = MibTableColumn
cslbxProbeUserName = _CslbxProbeUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 22),
    _CslbxProbeUserName_Type()
)
cslbxProbeUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeUserName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeUserName.setDescription("This object represents the user name required for authentication. This object is applicable for following value of 'cslbxProbeType' : httpprobe, httpsProbe telnetProbe, ftpProbe, ldapProbe, imapProbe, popProbe, radiusProbe, tacacsProbe.")
_CslbxProbePassword_Type = SnmpAdminString
_CslbxProbePassword_Object = MibTableColumn
cslbxProbePassword = _CslbxProbePassword_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 23),
    _CslbxProbePassword_Type()
)
cslbxProbePassword.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbePassword.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbePassword.setDescription("This object represents the password required for authentication. This object is applicable for following value of 'cslbxProbeType' : httpprobe, httpsProbe telnetProbe, ftpProbe, ldapProbe, imapProbe, popProbe, radiusProbe, tacacsProbe. This object returns zero length octet string when read.")


class _CslbxProbeConnTermination_Type(Integer32):
    """Custom type cslbxProbeConnTermination based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("graceful", 1),
          ("forced", 2))
    )


_CslbxProbeConnTermination_Type.__name__ = "Integer32"
_CslbxProbeConnTermination_Object = MibTableColumn
cslbxProbeConnTermination = _CslbxProbeConnTermination_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 24),
    _CslbxProbeConnTermination_Type()
)
cslbxProbeConnTermination.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeConnTermination.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeConnTermination.setDescription("This object specifies how the connections need to be terminated. The possible value(s) are : graceful : follow graceful handshake for terminating connections. forced : send RST to terminate connections. This object is applicable only for TCP based probes.")
_CslbxProbeSocketReuse_Type = TruthValue
_CslbxProbeSocketReuse_Object = MibTableColumn
cslbxProbeSocketReuse = _CslbxProbeSocketReuse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 25),
    _CslbxProbeSocketReuse_Type()
)
cslbxProbeSocketReuse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeSocketReuse.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeSocketReuse.setDescription("This object specifies whether to reuse the socket or not for the connection oriented probes. If set to 'true' same socket is re-used for multiple probes. If set to 'false' new socket will be created. This object is applicable only for TCP based probes.")


class _CslbxProbeSendDataType_Type(Integer32):
    """Custom type cslbxProbeSendDataType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ascii", 1),
          ("binary", 2))
    )


_CslbxProbeSendDataType_Type.__name__ = "Integer32"
_CslbxProbeSendDataType_Object = MibTableColumn
cslbxProbeSendDataType = _CslbxProbeSendDataType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 26),
    _CslbxProbeSendDataType_Type()
)
cslbxProbeSendDataType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeSendDataType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeSendDataType.setDescription("This object represents the data to be sent for the appropriate probes. The possible value(s) are: ascii : ASCII data binary : binary data. This object is used in conjunction with object 'cslbxProbeSendData'.")
_CslbxProbeSendData_Type = SnmpAdminString
_CslbxProbeSendData_Object = MibTableColumn
cslbxProbeSendData = _CslbxProbeSendData_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 27),
    _CslbxProbeSendData_Type()
)
cslbxProbeSendData.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeSendData.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeSendData.setDescription("This object represents the data to be sent for the appropriate probes. This object is applicable for following value(s) of cslbxProbeType : echoProbe fingerProbe sipProbe tcpProbe udpProbe.")


class _CslbxProbeState_Type(TruthValue):
    """Custom type cslbxProbeState based on TruthValue"""
    defaultValue = 2


_CslbxProbeState_Type.__name__ = "TruthValue"
_CslbxProbeState_Object = MibTableColumn
cslbxProbeState = _CslbxProbeState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 1, 1, 28),
    _CslbxProbeState_Type()
)
cslbxProbeState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxProbeState.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeState.setDescription("This object represents the state of the probe. When the probe is associated with a real server or server farm it will be active which is represented by value 'true'. When the probe is active and if the real server is administratively put into in-service, then the real server health monitoring will be started. When the probe is not associated with a real server or server farm it will be inactive which is represented by value 'false', so no health monitoring will be performed.")
_CslbxDnsProbeIpTable_Object = MibTable
cslbxDnsProbeIpTable = _CslbxDnsProbeIpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cslbxDnsProbeIpTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpTable.setDescription("The probing function monitors the health of real servers. The SLB device actively probes real servers to determine if they are healthy. This table is for configuring the parameters of DNS probes. In a DNS probe, resolution of a specific domain name is requested, and the resulting IP address must match one of a list of 'expected IP addresses' configured for that probe. This table stores the list of expected IP addresses for each DNS probe.")
_CslbxDnsProbeIpEntry_Object = MibTableRow
cslbxDnsProbeIpEntry = _CslbxDnsProbeIpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 2, 1)
)
cslbxDnsProbeIpEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxDnsProbeIpProbeName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxDnsProbeIpAddressType"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxDnsProbeIpAddress"),
)
if mibBuilder.loadTexts:
    cslbxDnsProbeIpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpEntry.setDescription("The IP address in this entry is a valid response to a request for resolution of the domain name associated with the DNS probe in this entry.")
_CslbxDnsProbeIpProbeName_Type = SlbServerString
_CslbxDnsProbeIpProbeName_Object = MibTableColumn
cslbxDnsProbeIpProbeName = _CslbxDnsProbeIpProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 2, 1, 1),
    _CslbxDnsProbeIpProbeName_Type()
)
cslbxDnsProbeIpProbeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpProbeName.setDescription("The name of the DNS probe.")
_CslbxDnsProbeIpAddressType_Type = InetAddressType
_CslbxDnsProbeIpAddressType_Object = MibTableColumn
cslbxDnsProbeIpAddressType = _CslbxDnsProbeIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 2, 1, 2),
    _CslbxDnsProbeIpAddressType_Type()
)
cslbxDnsProbeIpAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpAddressType.setDescription("The type of address stored in cslbxDnsProbeIpAddress.")


class _CslbxDnsProbeIpAddress_Type(InetAddress):
    """Custom type cslbxDnsProbeIpAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 20),
    )


_CslbxDnsProbeIpAddress_Type.__name__ = "InetAddress"
_CslbxDnsProbeIpAddress_Object = MibTableColumn
cslbxDnsProbeIpAddress = _CslbxDnsProbeIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 2, 1, 3),
    _CslbxDnsProbeIpAddress_Type()
)
cslbxDnsProbeIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpAddress.setDescription("The IP address that may be expected in response to a DNS probe from a 'healthy' real DNS server.")
_CslbxDnsProbeIpRowStatus_Type = RowStatus
_CslbxDnsProbeIpRowStatus_Object = MibTableColumn
cslbxDnsProbeIpRowStatus = _CslbxDnsProbeIpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 2, 1, 4),
    _CslbxDnsProbeIpRowStatus_Type()
)
cslbxDnsProbeIpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxDnsProbeIpRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxDnsProbeIpTable following the RowStatus textual convention.")
_CslbxProbeHeaderCfgTable_Object = MibTable
cslbxProbeHeaderCfgTable = _CslbxProbeHeaderCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 3)
)
if mibBuilder.loadTexts:
    cslbxProbeHeaderCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHeaderCfgTable.setDescription("The probing function monitors the health of real servers. The SLB device actively probes real servers to determine if they are healthy. This table is for configuring the parameters of HTTP probes. In particular, each HTTP probe request may be sent with a number of fixed HTTP headers. This table defines such fixed HTTP headers sent with HTTP probes.")
_CslbxProbeHeaderCfgEntry_Object = MibTableRow
cslbxProbeHeaderCfgEntry = _CslbxProbeHeaderCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 3, 1)
)
cslbxProbeHeaderCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHeaderProbeName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHeaderFieldName"),
)
if mibBuilder.loadTexts:
    cslbxProbeHeaderCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHeaderCfgEntry.setDescription("This entry defines the HTTP header value of a particular HTTP header name sent with a particular HTTP probe, served by a particular SLB entity.")
_CslbxProbeHeaderProbeName_Type = SlbServerString
_CslbxProbeHeaderProbeName_Object = MibTableColumn
cslbxProbeHeaderProbeName = _CslbxProbeHeaderProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 3, 1, 1),
    _CslbxProbeHeaderProbeName_Type()
)
cslbxProbeHeaderProbeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxProbeHeaderProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHeaderProbeName.setDescription("The name of the HTTP probe.")


class _CslbxProbeHeaderFieldName_Type(SnmpAdminString):
    """Custom type cslbxProbeHeaderFieldName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CslbxProbeHeaderFieldName_Type.__name__ = "SnmpAdminString"
_CslbxProbeHeaderFieldName_Object = MibTableColumn
cslbxProbeHeaderFieldName = _CslbxProbeHeaderFieldName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 3, 1, 2),
    _CslbxProbeHeaderFieldName_Type()
)
cslbxProbeHeaderFieldName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxProbeHeaderFieldName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHeaderFieldName.setDescription("An HTTP header of this name is transmitted in the HTTP request sent by this probe.")
_CslbxProbeHeaderFieldValue_Type = SnmpAdminString
_CslbxProbeHeaderFieldValue_Object = MibTableColumn
cslbxProbeHeaderFieldValue = _CslbxProbeHeaderFieldValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 3, 1, 3),
    _CslbxProbeHeaderFieldValue_Type()
)
cslbxProbeHeaderFieldValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeHeaderFieldValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHeaderFieldValue.setDescription("The HTTP header value associated with the HTTP header name given by cslbxProbeHeaderFieldName.")
_CslbxProbeHeaderRowStatus_Type = RowStatus
_CslbxProbeHeaderRowStatus_Object = MibTableColumn
cslbxProbeHeaderRowStatus = _CslbxProbeHeaderRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 3, 1, 4),
    _CslbxProbeHeaderRowStatus_Type()
)
cslbxProbeHeaderRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeHeaderRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHeaderRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxProbeHeaderTable following the RowStatus textual convention.")
_CslbxProbeExpectStatusCfgTable_Object = MibTable
cslbxProbeExpectStatusCfgTable = _CslbxProbeExpectStatusCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 4)
)
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusCfgTable.setDescription("The probing function monitors the health of real servers. The SLB device actively probes real servers to determine if they are healthy. This table is for configuring the expect status codes returned by a server.")
_CslbxProbeExpectStatusCfgEntry_Object = MibTableRow
cslbxProbeExpectStatusCfgEntry = _CslbxProbeExpectStatusCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 4, 1)
)
cslbxProbeExpectStatusCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeExpectStatusProbeName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeExpectStatusMinValue"),
)
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusCfgEntry.setDescription("This entry provides the configuration of a range of expect status codes for a particular probe, served by a particular SLB entity.")
_CslbxProbeExpectStatusProbeName_Type = SlbServerString
_CslbxProbeExpectStatusProbeName_Object = MibTableColumn
cslbxProbeExpectStatusProbeName = _CslbxProbeExpectStatusProbeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 4, 1, 1),
    _CslbxProbeExpectStatusProbeName_Type()
)
cslbxProbeExpectStatusProbeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusProbeName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusProbeName.setDescription("The name of the probe.")
_CslbxProbeExpectStatusMinValue_Type = Unsigned32
_CslbxProbeExpectStatusMinValue_Object = MibTableColumn
cslbxProbeExpectStatusMinValue = _CslbxProbeExpectStatusMinValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 4, 1, 2),
    _CslbxProbeExpectStatusMinValue_Type()
)
cslbxProbeExpectStatusMinValue.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusMinValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusMinValue.setDescription("The starting value of the expect status code range.")
_CslbxProbeExpectStatusMaxValue_Type = Unsigned32
_CslbxProbeExpectStatusMaxValue_Object = MibTableColumn
cslbxProbeExpectStatusMaxValue = _CslbxProbeExpectStatusMaxValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 4, 1, 3),
    _CslbxProbeExpectStatusMaxValue_Type()
)
cslbxProbeExpectStatusMaxValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusMaxValue.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusMaxValue.setDescription("The ending value of the expect status code range.")
_CslbxProbeExpectStatusRowStatus_Type = RowStatus
_CslbxProbeExpectStatusRowStatus_Object = MibTableColumn
cslbxProbeExpectStatusRowStatus = _CslbxProbeExpectStatusRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 4, 1, 4),
    _CslbxProbeExpectStatusRowStatus_Type()
)
cslbxProbeExpectStatusRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeExpectStatusRowStatus.setDescription("The object used by a management station to create or delete the row entry in cslbxProbeExpectStatusCfgTable following the RowStatus textual convention.")
_CslbxProbeHTTPCfgTable_Object = MibTable
cslbxProbeHTTPCfgTable = _CslbxProbeHTTPCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5)
)
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgTable.setDescription("This table is for configuring attributes applicable to HTTP and HTTPS probes. This table supports configuration of the probe attributes in addition to the HTTP attributes configured in cslbxProbeCfgTable. Following objects from cslbxProbeCfgTable are applicable to HTTP/HTTPS probe: cslbxProbeAlternateDestAddrType cslbxProbeAlternateDestAddr cslbxProbeRouteMethod cslbxProbeHttpRequestMethod cslbxProbeHttpRequestUrl cslbxProbePort cslbxProbeUserName cslbxProbePassword cslbxProbeInterval cslbxProbeRetries cslbxProbeFailedInterval cslbxProbeReceiveTimeout cslbxProbeTcpOpenTimeout cslbxProbeConnTermination cslbxProbePriority cslbxProbePassCount An HTTP probe establishes an HTTP connection to a real server and then sends an HTTP request and verifies the response. This table is applicable only for the instance value of cslbxProbeType 'httpProbe' or 'httpsProbe'.")
_CslbxProbeHTTPCfgEntry_Object = MibTableRow
cslbxProbeHTTPCfgEntry = _CslbxProbeHTTPCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1)
)
cslbxProbeHTTPCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
)
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgEntry.setDescription("An entry in HTTP Probe configuration table. An entry is created in the table when an entry is created in cslbxProbeCfgTable with cslbxProbeType 'httpProbe' or 'httpsProbe'. An entry is deleted from this table when corresponding entry (identified by the indices) is deleted from cslbxProbeCfgTable. Following objects are applicable to both HTTP and HTTPS Probes: cslbxProbeHTTPCfgVersion cslbxProbeHTTPCfgPersistence cslbxProbeHTTPCfgHashValid cslbxProbeHTTPCfgHashName Following objects are applicable only for HTTPS Probes: cslbxProbeHTTPCfgCipherSuite cslbxProbeHTTPCfgSslTlsVersion cslbxProbeHTTPCfgSslSessionReuse. The 'cslbxProbeName' refers to the probe which is created by adding an entry in 'cslbxProbeCfgTable' with cslbxProbeType 'httpProbe' or 'httpsProbe'.")


class _CslbxProbeHTTPCfgVersion_Type(Integer32):
    """Custom type cslbxProbeHTTPCfgVersion based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("httpOneDotZero", 1),
          ("httpOneDotOne", 2))
    )


_CslbxProbeHTTPCfgVersion_Type.__name__ = "Integer32"
_CslbxProbeHTTPCfgVersion_Object = MibTableColumn
cslbxProbeHTTPCfgVersion = _CslbxProbeHTTPCfgVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 1),
    _CslbxProbeHTTPCfgVersion_Type()
)
cslbxProbeHTTPCfgVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgVersion.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgVersion.setReference("RFC 1945 - Hypertext Transfer Protocol - HTTP/1.0 RFC 2616 - Hypertext Transfer Protocol - HTTP/1.1.")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgVersion.setDescription("This object represents HTTP version for the probe. The 'htpOneDotZero' specifies HTTP 1.0 protocol. The 'htpOneDotOne' specifies HTTP 1.1 protocol.")


class _CslbxProbeHTTPCfgPersistence_Type(TruthValue):
    """Custom type cslbxProbeHTTPCfgPersistence based on TruthValue"""
    defaultValue = 2


_CslbxProbeHTTPCfgPersistence_Type.__name__ = "TruthValue"
_CslbxProbeHTTPCfgPersistence_Object = MibTableColumn
cslbxProbeHTTPCfgPersistence = _CslbxProbeHTTPCfgPersistence_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 2),
    _CslbxProbeHTTPCfgPersistence_Type()
)
cslbxProbeHTTPCfgPersistence.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgPersistence.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgPersistence.setDescription("This object enables/disables persistence for HTTP(for both 1.0 and 1.1) probes. The pure HTTP/1.0 requires that a seperate TCP connection to be opened for each downloaded object. The persistence allows TCP connections to be re-used while requesting multiple objects without incurring a overhead of opening a new TCP connection.")


class _CslbxProbeHTTPCfgHashValid_Type(TruthValue):
    """Custom type cslbxProbeHTTPCfgHashValid based on TruthValue"""
    defaultValue = 2


_CslbxProbeHTTPCfgHashValid_Type.__name__ = "TruthValue"
_CslbxProbeHTTPCfgHashValid_Object = MibTableColumn
cslbxProbeHTTPCfgHashValid = _CslbxProbeHTTPCfgHashValid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 3),
    _CslbxProbeHTTPCfgHashValid_Type()
)
cslbxProbeHTTPCfgHashValid.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgHashValid.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgHashValid.setDescription("This object enables the hash functionality. If set to 'true', the cslbxProbeHTTPCfgHashName is used. If set 'false' the value specified in cslbxProbeHTTPCfgHashName is not used.")
_CslbxProbeHTTPCfgHashName_Type = SnmpAdminString
_CslbxProbeHTTPCfgHashName_Object = MibTableColumn
cslbxProbeHTTPCfgHashName = _CslbxProbeHTTPCfgHashName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 4),
    _CslbxProbeHTTPCfgHashName_Type()
)
cslbxProbeHTTPCfgHashName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgHashName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgHashName.setDescription("This object specifies the hash value for the probe.")


class _CslbxProbeHTTPCfgCipherSuite_Type(Integer32):
    """Custom type cslbxProbeHTTPCfgCipherSuite based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13)
        )
    )
    namedValues = NamedValues(
        *(("rsaOther", 1),
          ("rsaAny", 2),
          ("rsaWithRc4128Md5", 3),
          ("rsaWithRc4128Sha", 4),
          ("rsaWithdesCbcSha", 5),
          ("rsaWith3desEdeCbcSha", 6),
          ("rsaExportWithRc440Md5", 7),
          ("rsaExportWithDes40CbcSha", 8),
          ("rsaExport1024WithRc456Md5", 9),
          ("rsaExport1024WithDesCbcSha", 10),
          ("rsaExport1024WithRc456Sha", 11),
          ("rsaWithAes128CbcSha", 12),
          ("rsaWithAes256cbcSha", 13))
    )


_CslbxProbeHTTPCfgCipherSuite_Type.__name__ = "Integer32"
_CslbxProbeHTTPCfgCipherSuite_Object = MibTableColumn
cslbxProbeHTTPCfgCipherSuite = _CslbxProbeHTTPCfgCipherSuite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 5),
    _CslbxProbeHTTPCfgCipherSuite_Type()
)
cslbxProbeHTTPCfgCipherSuite.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgCipherSuite.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgCipherSuite.setReference("RFC 2246 - TLS Protocol version 1.0.")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgCipherSuite.setDescription("This object represents SSL Cipher suites to be used for HTTPS probes. The value 'rsa_any' is used for selecting a random cipher. The value 'rsaOther' specifies value other than those defined in the object. This value can not be written.")


class _CslbxProbeHTTPCfgSslTlsVersion_Type(Integer32):
    """Custom type cslbxProbeHTTPCfgSslTlsVersion based on Integer32"""
    defaultValue = 3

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
        *(("other", 1),
          ("sslv2", 2),
          ("sslv3", 3),
          ("tlsv1", 4),
          ("all", 5))
    )


_CslbxProbeHTTPCfgSslTlsVersion_Type.__name__ = "Integer32"
_CslbxProbeHTTPCfgSslTlsVersion_Object = MibTableColumn
cslbxProbeHTTPCfgSslTlsVersion = _CslbxProbeHTTPCfgSslTlsVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 6),
    _CslbxProbeHTTPCfgSslTlsVersion_Type()
)
cslbxProbeHTTPCfgSslTlsVersion.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgSslTlsVersion.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgSslTlsVersion.setReference("RFC 2246 - The TLS Protocol Version 1.0.")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgSslTlsVersion.setDescription("This object represents the version of the SSL/TLS protocol. The possible value(s) are : other : Version not applicable. This value can not be set by the user. sslv2 : SSL Version 2.0. sslv3 : SSL Version 3.0. tlsv1 : TLS Version 1.0. all : All supported versions as reported in cslbxProbeHTTPSslTlsVersionSupported object.")
_CslbxProbeHTTPCfgSslSessionReuse_Type = TruthValue
_CslbxProbeHTTPCfgSslSessionReuse_Object = MibTableColumn
cslbxProbeHTTPCfgSslSessionReuse = _CslbxProbeHTTPCfgSslSessionReuse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 7),
    _CslbxProbeHTTPCfgSslSessionReuse_Type()
)
cslbxProbeHTTPCfgSslSessionReuse.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgSslSessionReuse.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPCfgSslSessionReuse.setDescription("This object enables/disables reusing of the SSL Session ID. If set to 'true', SSL session ID will be reused. If set to 'false', SSL session ID will not be reused. In SSL, a new session ID is created every time the client and the SSL module go through a full key exchange and establish a new master secret key. Enabling this object allows the SSL module to reuse the master key on subsequent connections with the client, which can speed up the SSL negotiation process.")


class _CslbxProbeHTTPSslTlsVersionSupported_Type(Bits):
    """Custom type cslbxProbeHTTPSslTlsVersionSupported based on Bits"""
    namedValues = NamedValues(
        *(("sslv3", 0),
          ("tlsv1", 1))
    )

_CslbxProbeHTTPSslTlsVersionSupported_Type.__name__ = "Bits"
_CslbxProbeHTTPSslTlsVersionSupported_Object = MibTableColumn
cslbxProbeHTTPSslTlsVersionSupported = _CslbxProbeHTTPSslTlsVersionSupported_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 5, 1, 8),
    _CslbxProbeHTTPSslTlsVersionSupported_Type()
)
cslbxProbeHTTPSslTlsVersionSupported.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cslbxProbeHTTPSslTlsVersionSupported.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeHTTPSslTlsVersionSupported.setDescription("This object identifies the supported SSL/TLS versions. sslv3 - SSL version 3.0. tlsv1 - TLS version 1.0.")
_CslbxProbeSIPCfgTable_Object = MibTable
cslbxProbeSIPCfgTable = _CslbxProbeSIPCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 6)
)
if mibBuilder.loadTexts:
    cslbxProbeSIPCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeSIPCfgTable.setDescription("This table is for configuring attributes applicable to SIP probes. The Session Initiation Protocol (SIP) is an ASCII-based, application-layer control protocol that can be used to establish, maintain, and terminate calls between two or more endpoints. SIP is an alternative protocol developed by the Internet Engineering Task Force (IETF) for multimedia conferencing over IP. This table supports configuration of the probe attributes in addition to the attributes configured in cslbxProbeCfgTable. Following objects from cslbxProbeCfgTable are applicable to SIP probe: cslbxProbeAlternateDestAddrType cslbxProbeAlternateDestAddr cslbxProbeRouteMethod cslbxProbePort cslbxProbeUserName cslbxProbePassword cslbxProbeInterval cslbxProbeRetries cslbxProbeFailedInterval cslbxProbeReceiveTimeout cslbxProbeTcpOpenTimeout cslbxProbeConnTermination cslbxProbeSocketReuse cslbxProbePassCount This table is applicable only if the value of cslbxProbeType is 'sipProbe'.")
_CslbxProbeSIPCfgEntry_Object = MibTableRow
cslbxProbeSIPCfgEntry = _CslbxProbeSIPCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 6, 1)
)
cslbxProbeSIPCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
)
if mibBuilder.loadTexts:
    cslbxProbeSIPCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeSIPCfgEntry.setDescription("An entry in SIP Probe configuration table. An entry is created in the table when an entry is created in cslbxProbeCfgTable with cslbxProbeType 'sipProbe'. An entry is deleted from this table when corresponding entry (identified by the indices) is deleted from cslbxProbeCfgTable. The 'cslbxProbeName' refers to the probe which is created by adding an entry in 'cslbxProbeCfgTable' with cslbxProbeType 'sipProbe'.")


class _CslbxProbeSIPRegAddress_Type(SnmpAdminString):
    """Custom type cslbxProbeSIPRegAddress based on SnmpAdminString"""
    defaultValue = OctetString("")

    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CslbxProbeSIPRegAddress_Type.__name__ = "SnmpAdminString"
_CslbxProbeSIPRegAddress_Object = MibTableColumn
cslbxProbeSIPRegAddress = _CslbxProbeSIPRegAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 6, 1, 1),
    _CslbxProbeSIPRegAddress_Type()
)
cslbxProbeSIPRegAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeSIPRegAddress.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeSIPRegAddress.setDescription("This object represents the Registration address used in SIP protocol. Users in a SIP network are identified by unique SIP addresses. A SIP address is similar to an e-mail address and is in the format of 'sip:userID@gateway.com'. The userID can be either a user name or an E.164 address. An E.164 address is a telephone number with a string of decimal digits that uniquely indicates the public network termination point. The number contains the information necessary to route the call to this termination point.")
_CslbxProbeFTPCfgTable_Object = MibTable
cslbxProbeFTPCfgTable = _CslbxProbeFTPCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 7)
)
if mibBuilder.loadTexts:
    cslbxProbeFTPCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeFTPCfgTable.setDescription("This table is for configuring attributes applicable to FTP probes. This table supports configuration of the probe attributes in addition to the FTP attributes configured in cslbxProbeCfgTable. Following objects from cslbxProbeCfgTable are applicable to FTP probe: cslbxProbeAlternateDestAddrType cslbxProbeAlternateDestAddr cslbxProbeRouteMethod cslbxProbePort cslbxProbeUserName cslbxProbePassword cslbxProbeInterval cslbxProbeRetries cslbxProbeFailedInterval cslbxProbeReceiveTimeout cslbxProbeTcpOpenTimeout cslbxProbeConnTermination cslbxProbeSocketReuse cslbxProbePassCount This table is applicable only if the value of cslbxProbeType is 'ftpProbe'.")
_CslbxProbeFTPCfgEntry_Object = MibTableRow
cslbxProbeFTPCfgEntry = _CslbxProbeFTPCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 7, 1)
)
cslbxProbeFTPCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
)
if mibBuilder.loadTexts:
    cslbxProbeFTPCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeFTPCfgEntry.setDescription("An entry in FTP Probe configuration table. Each entry represents the FTP request, File name and File type. An entry is created in the table when an entry is created in cslbxProbeCfgTable with cslbxProbeType 'ftpProbe'. An entry is deleted from this table when corresponding entry (identified by the indices) is deleted from cslbxProbeCfgTable. The 'cslbxProbeName' refers to the probe which is created by adding an entry in 'cslbxProbeCfgTable' with cslbxProbeType 'ftpProbe'.")


class _CslbxProbeFtpRequestMethod_Type(Integer32):
    """Custom type cslbxProbeFtpRequestMethod based on Integer32"""
    defaultValue = 3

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
        *(("other", 1),
          ("ls", 2),
          ("get", 3),
          ("put", 4))
    )


_CslbxProbeFtpRequestMethod_Type.__name__ = "Integer32"
_CslbxProbeFtpRequestMethod_Object = MibTableColumn
cslbxProbeFtpRequestMethod = _CslbxProbeFtpRequestMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 7, 1, 1),
    _CslbxProbeFtpRequestMethod_Type()
)
cslbxProbeFtpRequestMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeFtpRequestMethod.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeFtpRequestMethod.setDescription("This object identifies the FTP request to be used in FTP probe packets. The possible value(s) are: other : other than the values mentioned below. This value can not be written. ls : list files. get : Get request. put : Put request.")


class _CslbxProbeFtpRequestFileName_Type(SlbUrlString):
    """Custom type cslbxProbeFtpRequestFileName based on SlbUrlString"""
    defaultValue = OctetString("")


_CslbxProbeFtpRequestFileName_Type.__name__ = "SlbUrlString"
_CslbxProbeFtpRequestFileName_Object = MibTableColumn
cslbxProbeFtpRequestFileName = _CslbxProbeFtpRequestFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 7, 1, 2),
    _CslbxProbeFtpRequestFileName_Type()
)
cslbxProbeFtpRequestFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeFtpRequestFileName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeFtpRequestFileName.setDescription("The string representing the File Name used in FTP Probe.")


class _CslbxProbeFtpRequestFileType_Type(Integer32):
    """Custom type cslbxProbeFtpRequestFileType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ascii", 1),
          ("binary", 2))
    )


_CslbxProbeFtpRequestFileType_Type.__name__ = "Integer32"
_CslbxProbeFtpRequestFileType_Object = MibTableColumn
cslbxProbeFtpRequestFileType = _CslbxProbeFtpRequestFileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 7, 1, 3),
    _CslbxProbeFtpRequestFileType_Type()
)
cslbxProbeFtpRequestFileType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeFtpRequestFileType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeFtpRequestFileType.setDescription("This object specifies the type of the data transferred from/to in case of FTP requests.")
_CslbxProbeTFTPCfgTable_Object = MibTable
cslbxProbeTFTPCfgTable = _CslbxProbeTFTPCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 8)
)
if mibBuilder.loadTexts:
    cslbxProbeTFTPCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeTFTPCfgTable.setDescription("This table is for configuring attributes applicable to TFTP probes. This table supports configuration of the probe attributes in addition to the TFTP attributes configured in cslbxProbeCfgTable. Following objects from cslbxProbeCfgTable are applicable to TFTP probe: cslbxProbeAlternateDestAddrType cslbxProbeAlternateDestAddr cslbxProbePort cslbxProbeInterval cslbxProbeRetries cslbxProbeFailedInterval cslbxProbePassCount This table is applicable only if the value of cslbxProbeType is 'tftpProbe'.")
_CslbxProbeTFTPCfgEntry_Object = MibTableRow
cslbxProbeTFTPCfgEntry = _CslbxProbeTFTPCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 8, 1)
)
cslbxProbeTFTPCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
)
if mibBuilder.loadTexts:
    cslbxProbeTFTPCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeTFTPCfgEntry.setDescription("An entry in TFTP Probe configuration table. Each entry represents the TFTP probe related parameters. An entry is created in the table when an entry is created in cslbxProbeCfgTable with cslbxProbeType 'tftpProbe'. An entry is deleted from this table when correspnding entry (identified by the indices) is deleted from cslbxProbeCfgTable. The 'cslbxProbeName' refers to the probe which is created by adding an entry in 'cslbxProbeCfgTable' with cslbxProbeType 'tftpProbe'.")


class _CslbxProbeTftpRequestMethod_Type(Integer32):
    """Custom type cslbxProbeTftpRequestMethod based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("get", 1),
          ("put", 2))
    )


_CslbxProbeTftpRequestMethod_Type.__name__ = "Integer32"
_CslbxProbeTftpRequestMethod_Object = MibTableColumn
cslbxProbeTftpRequestMethod = _CslbxProbeTftpRequestMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 8, 1, 1),
    _CslbxProbeTftpRequestMethod_Type()
)
cslbxProbeTftpRequestMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeTftpRequestMethod.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeTftpRequestMethod.setDescription("This object identifies the TFTP request to be used in TFTP probe packets. The possible value(s) are: get : Get request. put : Put request.")


class _CslbxProbeTftpRequestFileName_Type(SlbUrlString):
    """Custom type cslbxProbeTftpRequestFileName based on SlbUrlString"""
    defaultValue = OctetString("")


_CslbxProbeTftpRequestFileName_Type.__name__ = "SlbUrlString"
_CslbxProbeTftpRequestFileName_Object = MibTableColumn
cslbxProbeTftpRequestFileName = _CslbxProbeTftpRequestFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 8, 1, 2),
    _CslbxProbeTftpRequestFileName_Type()
)
cslbxProbeTftpRequestFileName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeTftpRequestFileName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeTftpRequestFileName.setDescription("The string representing the File Name used in TFTP Probe.")


class _CslbxProbeTftpRequestFileType_Type(Integer32):
    """Custom type cslbxProbeTftpRequestFileType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ascii", 1),
          ("binary", 2))
    )


_CslbxProbeTftpRequestFileType_Type.__name__ = "Integer32"
_CslbxProbeTftpRequestFileType_Object = MibTableColumn
cslbxProbeTftpRequestFileType = _CslbxProbeTftpRequestFileType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 8, 1, 3),
    _CslbxProbeTftpRequestFileType_Type()
)
cslbxProbeTftpRequestFileType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeTftpRequestFileType.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeTftpRequestFileType.setDescription("This object specifies the type of the data transferred from/to in case of FTP requests.")
_CslbxProbeIMAPCfgTable_Object = MibTable
cslbxProbeIMAPCfgTable = _CslbxProbeIMAPCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 9)
)
if mibBuilder.loadTexts:
    cslbxProbeIMAPCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeIMAPCfgTable.setDescription("This table is for configuring attributes applicable to IMAP probe. This table supports configuration of the probe attributes in addition to the IMAP attributes configured in cslbxProbeCfgTable. Following objects from cslbxProbeCfgTable are applicable to IMAP probe: cslbxProbeAlternateDestAddrType cslbxProbeAlternateDestAddr cslbxProbeRouteMethod cslbxProbePort cslbxProbeUserName cslbxProbePassword cslbxProbeInterval cslbxProbeRetries cslbxProbeFailedInterval cslbxProbeReceiveTimeout cslbxProbeConnTermination cslbxProbePriority cslbxProbePassCount An IMAP probe initiates a IMAP session and then attempts to retrieve e-mail from the server and verifies the response. This table is applicable only if the value of cslbxProbeType is 'imapProbe'.")
_CslbxProbeIMAPCfgEntry_Object = MibTableRow
cslbxProbeIMAPCfgEntry = _CslbxProbeIMAPCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 9, 1)
)
cslbxProbeIMAPCfgEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
)
if mibBuilder.loadTexts:
    cslbxProbeIMAPCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeIMAPCfgEntry.setDescription("An entry in IMAP Probe configuration table. Each entry represents the IMAP probe related parameters. An entry is created in the table when an entry is created in cslbxProbeCfgTable with cslbxProbeType 'imapProbe'. An entry is deleted from this table when corresponding entry (identified by the indices) is deleted from cslbxProbeCfgTable. The 'cslbxProbeName' refers to the probe which is created by adding an entry in 'cslbxProbeCfgTable' with cslbxProbeType 'imapProbe'.")


class _CslbxProbeIMAPMailBox_Type(SnmpAdminString):
    """Custom type cslbxProbeIMAPMailBox based on SnmpAdminString"""
    defaultValue = OctetString("")


_CslbxProbeIMAPMailBox_Type.__name__ = "SnmpAdminString"
_CslbxProbeIMAPMailBox_Object = MibTableColumn
cslbxProbeIMAPMailBox = _CslbxProbeIMAPMailBox_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 9, 1, 1),
    _CslbxProbeIMAPMailBox_Type()
)
cslbxProbeIMAPMailBox.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeIMAPMailBox.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeIMAPMailBox.setReference("RFC 1730 Section 5.1 Mailbox Naming.")
if mibBuilder.loadTexts:
    cslbxProbeIMAPMailBox.setDescription("This object is used for configuring the IMAP Mailbox value.")


class _CslbxProbeIMAPMethodName_Type(SnmpAdminString):
    """Custom type cslbxProbeIMAPMethodName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CslbxProbeIMAPMethodName_Type.__name__ = "SnmpAdminString"
_CslbxProbeIMAPMethodName_Object = MibTableColumn
cslbxProbeIMAPMethodName = _CslbxProbeIMAPMethodName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 254, 1, 6, 9, 1, 2),
    _CslbxProbeIMAPMethodName_Type()
)
cslbxProbeIMAPMethodName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cslbxProbeIMAPMethodName.setStatus("current")
if mibBuilder.loadTexts:
    cslbxProbeIMAPMethodName.setReference("RFC 1730 Section 6.1 Client commands - Any State. RFC 1730 Section 6.4 Client commands - Selected State.")
if mibBuilder.loadTexts:
    cslbxProbeIMAPMethodName.setDescription("This object is used for configuring the IMAP method. The value can be any IMAP method. Some of the example(s) are: FETCH, NOOP, STAT, RETR")
_CiscoSlbHealthMonMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSlbHealthMonMIBNotifs = _CiscoSlbHealthMonMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 0)
)
_CiscoSlbHealthMonMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSlbHealthMonMIBObjects = _CiscoSlbHealthMonMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1)
)
_CshMonSfarmProbes_ObjectIdentity = ObjectIdentity
cshMonSfarmProbes = _CshMonSfarmProbes_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1)
)
_CshMonSfarmRealProbeStatsTable_Object = MibTable
cshMonSfarmRealProbeStatsTable = _CshMonSfarmRealProbeStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeStatsTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeStatsTable.setDescription("This table provides the statistics of a probe applied to a real server. This will address probes configured under a serverfarm and also under a real server. Deprecated because of the change in index requirement.")
_CshMonSfarmRealProbeStatsEntry_Object = MibTableRow
cshMonSfarmRealProbeStatsEntry = _CshMonSfarmRealProbeStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1, 1)
)
cshMonSfarmRealProbeStatsEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
    (0, "CISCO-SLB-MIB", "slbServerFarmName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmRealServerName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmRealServerPort"),
)
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeStatsEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeStatsEntry.setReference("cesRealServerProbeTable and cesServerFarmRserverTable are defined in CISCO-ENHANCED-SLB-MIB. cslbxServerFarmProbeTable is defined in CISCO-SLB-EXT-MIB.")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeStatsEntry.setDescription("Each entry provides the probe related stats for a real server. In the following cases one or more entries get created: 1. An entry gets created when an entry is created in the cesRealServerProbeTable. 2. When an entry is created in cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName), then entries are created in this table with as many entries in cesServerFarmRserverTable (identified by INDEX slbServerFarmName) for the same server farm. 3. When an entry is created in cesServerFarmRserverTable (identified by INDEX slbServerFarmName), then entries are created in this table with as many entries in cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName) for the same server farm. In the following cases one or more entries get deleted: 1. An entry gets deleted when an entry is deleted from the cesRealServerProbeTable. 2. When an entry is deleted from cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName), then entries are deleted from this table with as many entries in cesServerFarmRserverTable (identified by INDEX slbServerFarmName) for the same server farm. 3. When an entry is deleted from cesServerFarmRserverTable (identified by INDEX slbServerFarmName), then entries are deleted from this table with as many entries in cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName) for the same server farm.")


class _CshMonSfarmRealServerName_Type(SnmpAdminString):
    """Custom type cshMonSfarmRealServerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CshMonSfarmRealServerName_Type.__name__ = "SnmpAdminString"
_CshMonSfarmRealServerName_Object = MibTableColumn
cshMonSfarmRealServerName = _CshMonSfarmRealServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1, 1, 1),
    _CshMonSfarmRealServerName_Type()
)
cshMonSfarmRealServerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshMonSfarmRealServerName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealServerName.setReference("cesServerFarmRserverTable and cesRealServerProbeTable are defined in CISCO-ENHANCED-SLB-MIB.")
if mibBuilder.loadTexts:
    cshMonSfarmRealServerName.setDescription("This object identifies the name (unique identifier) of the real server. This value must correspond to an entry in cesServerFarmRserverTable (identified by INDEX cesRserverName) or cesRealServerProbeTable (identified by INDEX cesRserverName).")
_CshMonSfarmRealServerPort_Type = InetPortNumber
_CshMonSfarmRealServerPort_Object = MibTableColumn
cshMonSfarmRealServerPort = _CshMonSfarmRealServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1, 1, 2),
    _CshMonSfarmRealServerPort_Type()
)
cshMonSfarmRealServerPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshMonSfarmRealServerPort.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealServerPort.setReference("cesServerFarmRserverTable and cesRealServerProbeTable are defined in CISCO-ENHANCED-SLB-MIB.")
if mibBuilder.loadTexts:
    cshMonSfarmRealServerPort.setDescription("The port number of the real server. The value zero specifies that port number is not used in conjunction with real server IP Address. This value must correspond to an entry in cesServerFarmRserverTable (identified by INDEX cesServerFarmRserverPort) or cesRealServerProbeTable (identified by INDEX cesServerFarmRserverPort).")
_CshMonSfarmRealProbesPassed_Type = Counter32
_CshMonSfarmRealProbesPassed_Object = MibTableColumn
cshMonSfarmRealProbesPassed = _CshMonSfarmRealProbesPassed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1, 1, 3),
    _CshMonSfarmRealProbesPassed_Type()
)
cshMonSfarmRealProbesPassed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbesPassed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbesPassed.setDescription("The number of probes passed for this real server. The probe is identified as pass if the real server returns a valid response.")
_CshMonSfarmRealProbesFailed_Type = Counter32
_CshMonSfarmRealProbesFailed_Object = MibTableColumn
cshMonSfarmRealProbesFailed = _CshMonSfarmRealProbesFailed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1, 1, 4),
    _CshMonSfarmRealProbesFailed_Type()
)
cshMonSfarmRealProbesFailed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbesFailed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbesFailed.setDescription("The number of probes failed for this real server. The probe is identified as failed if the real server fails to provide a valid response for a specified number of retries.")


class _CshMonSfarmRealProbeHealthMonState_Type(CiscoProbeHealthMonState):
    """Custom type cshMonSfarmRealProbeHealthMonState based on CiscoProbeHealthMonState"""
    defaultValue = 3


_CshMonSfarmRealProbeHealthMonState_Type.__name__ = "CiscoProbeHealthMonState"
_CshMonSfarmRealProbeHealthMonState_Object = MibTableColumn
cshMonSfarmRealProbeHealthMonState = _CshMonSfarmRealProbeHealthMonState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 1, 1, 5),
    _CshMonSfarmRealProbeHealthMonState_Type()
)
cshMonSfarmRealProbeHealthMonState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeHealthMonState.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmRealProbeHealthMonState.setDescription("The health monitor state of the probe for this real server.")
_CshMonProbeTypeStatsTable_Object = MibTable
cshMonProbeTypeStatsTable = _CshMonProbeTypeStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cshMonProbeTypeStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTypeStatsTable.setDescription("This table provides the accumulated statistics for each probe type.")
_CshMonProbeTypeStatsEntry_Object = MibTableRow
cshMonProbeTypeStatsEntry = _CshMonProbeTypeStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1)
)
cshMonProbeTypeStatsEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeType"),
)
if mibBuilder.loadTexts:
    cshMonProbeTypeStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTypeStatsEntry.setDescription("An entry in the cshMonProbeTypeStatsTable. 1. The entries in the table are created when the system boots up. 2. There is no use case where the entries gets deleted. The 'slbEntity'is used in identifying the module in which configuration is applied. The 'cslbxProbeType' identifies the type of the probe.")
_CshMonProbeTotalSentProbes_Type = Counter32
_CshMonProbeTotalSentProbes_Object = MibTableColumn
cshMonProbeTotalSentProbes = _CshMonProbeTotalSentProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 1),
    _CshMonProbeTotalSentProbes_Type()
)
cshMonProbeTotalSentProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalSentProbes.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalSentProbes.setDescription("This object identifies the number of probes sent to the real servers.")
_CshMonProbeTotalPassedProbes_Type = Counter32
_CshMonProbeTotalPassedProbes_Object = MibTableColumn
cshMonProbeTotalPassedProbes = _CshMonProbeTotalPassedProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 2),
    _CshMonProbeTotalPassedProbes_Type()
)
cshMonProbeTotalPassedProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalPassedProbes.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalPassedProbes.setDescription("This object identifies the number of passed probes. The probe is identified as pass if the real server returns a valid response.")
_CshMonProbeTotalConnectionErrors_Type = Counter32
_CshMonProbeTotalConnectionErrors_Object = MibTableColumn
cshMonProbeTotalConnectionErrors = _CshMonProbeTotalConnectionErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 3),
    _CshMonProbeTotalConnectionErrors_Type()
)
cshMonProbeTotalConnectionErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalConnectionErrors.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalConnectionErrors.setDescription("This object identifies the number of probes that received connection errors while trying to connect to the real server.")
_CshMonProbeTotalReceivedRSTs_Type = Counter32
_CshMonProbeTotalReceivedRSTs_Object = MibTableColumn
cshMonProbeTotalReceivedRSTs = _CshMonProbeTotalReceivedRSTs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 4),
    _CshMonProbeTotalReceivedRSTs_Type()
)
cshMonProbeTotalReceivedRSTs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalReceivedRSTs.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalReceivedRSTs.setDescription("This object identifies the number of probes that received TCP RST.")
_CshMonProbeTotalReceiveTimeouts_Type = Counter32
_CshMonProbeTotalReceiveTimeouts_Object = MibTableColumn
cshMonProbeTotalReceiveTimeouts = _CshMonProbeTotalReceiveTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 5),
    _CshMonProbeTotalReceiveTimeouts_Type()
)
cshMonProbeTotalReceiveTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalReceiveTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalReceiveTimeouts.setDescription("This object identifies the number of probes that suffered receive timeouts.")
_CshMonProbeTotalSendFailures_Type = Counter32
_CshMonProbeTotalSendFailures_Object = MibTableColumn
cshMonProbeTotalSendFailures = _CshMonProbeTotalSendFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 6),
    _CshMonProbeTotalSendFailures_Type()
)
cshMonProbeTotalSendFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalSendFailures.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalSendFailures.setDescription("This object identifies the number of probes failed due to internal errors. Internal errors are unexpected errors during configuration, scheduling or processing a probe.")
_CshMonProbeTotalFailedProbes_Type = Counter32
_CshMonProbeTotalFailedProbes_Object = MibTableColumn
cshMonProbeTotalFailedProbes = _CshMonProbeTotalFailedProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 7),
    _CshMonProbeTotalFailedProbes_Type()
)
cshMonProbeTotalFailedProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalFailedProbes.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalFailedProbes.setDescription("This object identifies the number of failed probes. The probe is identified as failed if the real server fails to provide a valid response for a specified number of retries.")
_CshMonProbeTotalRefusedConns_Type = Counter32
_CshMonProbeTotalRefusedConns_Object = MibTableColumn
cshMonProbeTotalRefusedConns = _CshMonProbeTotalRefusedConns_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 8),
    _CshMonProbeTotalRefusedConns_Type()
)
cshMonProbeTotalRefusedConns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalRefusedConns.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalRefusedConns.setDescription("This object identifies the number of probes whose connections were refused by the real servers.")
_CshMonProbeTotalOpenTimeouts_Type = Counter32
_CshMonProbeTotalOpenTimeouts_Object = MibTableColumn
cshMonProbeTotalOpenTimeouts = _CshMonProbeTotalOpenTimeouts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 9),
    _CshMonProbeTotalOpenTimeouts_Type()
)
cshMonProbeTotalOpenTimeouts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalOpenTimeouts.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalOpenTimeouts.setDescription("This object identifies the number of probes that received timeout while trying to open a connection to the real server.")
_CshMonProbeTotalActiveSockets_Type = Counter32
_CshMonProbeTotalActiveSockets_Object = MibTableColumn
cshMonProbeTotalActiveSockets = _CshMonProbeTotalActiveSockets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 2, 1, 10),
    _CshMonProbeTotalActiveSockets_Type()
)
cshMonProbeTotalActiveSockets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeTotalActiveSockets.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTotalActiveSockets.setDescription("This object identifies the number of probes that are currently using a socket in the system.")
_CshMonServerfarmRealProbeStatsTable_Object = MibTable
cshMonServerfarmRealProbeStatsTable = _CshMonServerfarmRealProbeStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeStatsTable.setDescription("This table provides the statistics of a probe applied to a real server. This will address probes configured under a serverfarm and also under a real server.")
_CshMonServerfarmRealProbeStatsEntry_Object = MibTableRow
cshMonServerfarmRealProbeStatsEntry = _CshMonServerfarmRealProbeStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1)
)
cshMonServerfarmRealProbeStatsEntry.setIndexNames(
    (0, "CISCO-SLB-MIB", "slbEntity"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeName"),
    (0, "CISCO-SLB-MIB", "slbServerFarmName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealServerName"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealServerPort"),
    (0, "CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeInheritedPort"),
)
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeStatsEntry.setReference("cesRealServerProbeTable and cesServerFarmRserverTable are defined in CISCO-ENHANCED-SLB-MIB. cslbxServerFarmProbeTable is defined in CISCO-SLB-EXT-MIB.")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeStatsEntry.setDescription("Each entry provides the probe related stats for a real server. Please refer to 'probe port inheritance' explained in this MODULE-IDENTITY description. In the following cases one or more entries get created: 1. When an entry is created in cesRealServerProbeTable, then an equal number of entries are created in this table for each inherited port associated with each probe instance. 2. When an entry is created in cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName), then entries are created in this table with as many entries in cesServerFarmRserverTable (identified by INDEX slbServerFarmName) for the same server farm multiplied by the number of inherited ports associated with each probe instance. 3. When an entry is created in cesServerFarmRserverTable (identified by INDEX slbServerFarmName), then entries are created in this table with as many entries in cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName) for the same server farm multiplied by the number of inherited ports associated with each probe instance. In the following cases one or more entries get deleted: 1. When an entry gets deleted from the cesRealServerProbeTable, then an equal number of entries are deleted in this table for each inherited port associated with each probe instance. 2. When an entry is deleted from cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName), then entries are deleted from this table with as many entries in cesServerFarmRserverTable (identified by INDEX slbServerFarmName) for the same server farm multiplied by the number of inherited ports associated with each probe instance. 3. When an entry is deleted from cesServerFarmRserverTable (identified by INDEX slbServerFarmName), then entries are deleted from this table with as many entries in cslbxServerFarmProbeTable (identified by INDEX cslbxServerFarmProbeFarmName) for the same server farm multiplied by the number of inherited ports associated with each probe instance.")


class _CshMonServerfarmRealServerName_Type(SnmpAdminString):
    """Custom type cshMonServerfarmRealServerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CshMonServerfarmRealServerName_Type.__name__ = "SnmpAdminString"
_CshMonServerfarmRealServerName_Object = MibTableColumn
cshMonServerfarmRealServerName = _CshMonServerfarmRealServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 1),
    _CshMonServerfarmRealServerName_Type()
)
cshMonServerfarmRealServerName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshMonServerfarmRealServerName.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealServerName.setReference("cesServerFarmRserverTable and cesRealServerProbeTable are defined in CISCO-ENHANCED-SLB-MIB.")
if mibBuilder.loadTexts:
    cshMonServerfarmRealServerName.setDescription("This object identifies the name (unique identifier) of the real server. This value must correspond to an entry in cesServerFarmRserverTable (identified by INDEX cesRserverName) or cesRealServerProbeTable (identified by INDEX cesRserverName).")
_CshMonServerfarmRealServerPort_Type = InetPortNumber
_CshMonServerfarmRealServerPort_Object = MibTableColumn
cshMonServerfarmRealServerPort = _CshMonServerfarmRealServerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 2),
    _CshMonServerfarmRealServerPort_Type()
)
cshMonServerfarmRealServerPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshMonServerfarmRealServerPort.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealServerPort.setReference("cesServerFarmRserverTable and cesRealServerProbeTable are defined in CISCO-ENHANCED-SLB-MIB.")
if mibBuilder.loadTexts:
    cshMonServerfarmRealServerPort.setDescription("This object identifies the port number of the real server. The value zero specifies that port number is not used in conjunction with real server ip address. This value must correspond to an entry in cesServerFarmRserverTable (identified by INDEX cesServerFarmRserverPort) or cesRealServerProbeTable (identified by INDEX cesServerFarmRserverPort).")
_CshMonProbeInheritedPort_Type = InetPortNumber
_CshMonProbeInheritedPort_Object = MibTableColumn
cshMonProbeInheritedPort = _CshMonProbeInheritedPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 3),
    _CshMonProbeInheritedPort_Type()
)
cshMonProbeInheritedPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cshMonProbeInheritedPort.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeInheritedPort.setDescription("This object identifies the port number which is inherited by the probe instance. Please refer to probe port inheritance concept explained in this MODULE-IDENTITY description.")
_CshMonServerfarmRealPassedProbes_Type = Counter32
_CshMonServerfarmRealPassedProbes_Object = MibTableColumn
cshMonServerfarmRealPassedProbes = _CshMonServerfarmRealPassedProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 4),
    _CshMonServerfarmRealPassedProbes_Type()
)
cshMonServerfarmRealPassedProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonServerfarmRealPassedProbes.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealPassedProbes.setDescription("This object identifies the number of probes passed for this real server. The probe is identified as pass if the real server returns a valid response.")
_CshMonServerfarmRealFailedProbes_Type = Counter32
_CshMonServerfarmRealFailedProbes_Object = MibTableColumn
cshMonServerfarmRealFailedProbes = _CshMonServerfarmRealFailedProbes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 5),
    _CshMonServerfarmRealFailedProbes_Type()
)
cshMonServerfarmRealFailedProbes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonServerfarmRealFailedProbes.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealFailedProbes.setDescription("This object identifies the number of probes failed for this real server. The probe is identified as failed if the real server fails to provide a valid response for a specified number of retries.")


class _CshMonServerfarmRealProbeHealthMonState_Type(CiscoProbeHealthMonState):
    """Custom type cshMonServerfarmRealProbeHealthMonState based on CiscoProbeHealthMonState"""
    defaultValue = 3


_CshMonServerfarmRealProbeHealthMonState_Type.__name__ = "CiscoProbeHealthMonState"
_CshMonServerfarmRealProbeHealthMonState_Object = MibTableColumn
cshMonServerfarmRealProbeHealthMonState = _CshMonServerfarmRealProbeHealthMonState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 6),
    _CshMonServerfarmRealProbeHealthMonState_Type()
)
cshMonServerfarmRealProbeHealthMonState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeHealthMonState.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeHealthMonState.setDescription("This object identifies the health monitor state of the probe for this real server.")
_CshMonServerfarmRealProbeLastProbeTime_Type = DateAndTime
_CshMonServerfarmRealProbeLastProbeTime_Object = MibTableColumn
cshMonServerfarmRealProbeLastProbeTime = _CshMonServerfarmRealProbeLastProbeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 7),
    _CshMonServerfarmRealProbeLastProbeTime_Type()
)
cshMonServerfarmRealProbeLastProbeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeLastProbeTime.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeLastProbeTime.setDescription("This object indicates the date and time of the last probe.")
_CshMonServerfarmRealProbeLastActiveTime_Type = DateAndTime
_CshMonServerfarmRealProbeLastActiveTime_Object = MibTableColumn
cshMonServerfarmRealProbeLastActiveTime = _CshMonServerfarmRealProbeLastActiveTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 8),
    _CshMonServerfarmRealProbeLastActiveTime_Type()
)
cshMonServerfarmRealProbeLastActiveTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeLastActiveTime.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeLastActiveTime.setDescription("This object indicates the last date and time that the probe's state transitioned to 'active'.")
_CshMonServerfarmRealProbeLastFailedTime_Type = DateAndTime
_CshMonServerfarmRealProbeLastFailedTime_Object = MibTableColumn
cshMonServerfarmRealProbeLastFailedTime = _CshMonServerfarmRealProbeLastFailedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 9),
    _CshMonServerfarmRealProbeLastFailedTime_Type()
)
cshMonServerfarmRealProbeLastFailedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeLastFailedTime.setStatus("current")
if mibBuilder.loadTexts:
    cshMonServerfarmRealProbeLastFailedTime.setDescription("This object indicates the last date and time that the probes's state transitioned to 'failed'.")


class _CshMonProbeInheritedPortType_Type(CiscoProbeInheritedPortType):
    """Custom type cshMonProbeInheritedPortType based on CiscoProbeInheritedPortType"""
    defaultValue = 5


_CshMonProbeInheritedPortType_Type.__name__ = "CiscoProbeInheritedPortType"
_CshMonProbeInheritedPortType_Object = MibTableColumn
cshMonProbeInheritedPortType = _CshMonProbeInheritedPortType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 1, 3, 1, 10),
    _CshMonProbeInheritedPortType_Type()
)
cshMonProbeInheritedPortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cshMonProbeInheritedPortType.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeInheritedPortType.setDescription("This object indentifies the type of the inherited port for this probe instance.")
_CiscoSlbHealthMonNotifObjects_ObjectIdentity = ObjectIdentity
ciscoSlbHealthMonNotifObjects = _CiscoSlbHealthMonNotifObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 2)
)
_CshMonSocketOverusageCount_Type = Gauge32
_CshMonSocketOverusageCount_Object = MibScalar
cshMonSocketOverusageCount = _CshMonSocketOverusageCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 1, 2, 1),
    _CshMonSocketOverusageCount_Type()
)
cshMonSocketOverusageCount.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cshMonSocketOverusageCount.setStatus("current")
if mibBuilder.loadTexts:
    cshMonSocketOverusageCount.setDescription("This object identifies the number of times the probes socket usage exceeded 90% in that minute.")
_CiscoSlbHealthMonMIBConformance_ObjectIdentity = ObjectIdentity
ciscoSlbHealthMonMIBConformance = _CiscoSlbHealthMonMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2)
)
_CiscoSlbHealthMonMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSlbHealthMonMIBCompliances = _CiscoSlbHealthMonMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 1)
)
_CiscoSlbHealthMonMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSlbHealthMonMIBGroups = _CiscoSlbHealthMonMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2)
)

# Managed Objects groups

cslbHealthMonServerProbesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 1)
)
cslbHealthMonServerProbesGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeInterval"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeRetries"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeFailedInterval"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeReceiveTimeout"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeTcpOpenTimeout"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeAlternateDestAddrType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeAlternateDestAddr"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeDnsDomainName"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxDnsProbeIpRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeExpectStatusMaxValue"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeExpectStatusRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbePort"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeDescription"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeProtocolType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeRouteMethod"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbePriority"))
)
if mibBuilder.loadTexts:
    cslbHealthMonServerProbesGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cslbHealthMonServerProbesGroup.setDescription("The second revision of the collection of SLB server health probe objects.")

cslbHealthMonProbeCfgExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 2)
)
cslbHealthMonProbeCfgExtGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeUserName"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbePassword"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbePassCount"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeConnTermination"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeSocketReuse"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeSendDataType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeSendData"))
)
if mibBuilder.loadTexts:
    cslbHealthMonProbeCfgExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonProbeCfgExtGroup.setDescription("The collection of objects to configure probes in an SLB device.")

cslbHealthMonSIPProbesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 3)
)
cslbHealthMonSIPProbesGroup.setObjects(
    ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeSIPRegAddress")
)
if mibBuilder.loadTexts:
    cslbHealthMonSIPProbesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonSIPProbesGroup.setDescription("A collection of objects providing information specific to SIP Probes.")

cslbHealthMonFTPProbesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 4)
)
cslbHealthMonFTPProbesGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeFtpRequestMethod"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeFtpRequestFileName"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeFtpRequestFileType"))
)
if mibBuilder.loadTexts:
    cslbHealthMonFTPProbesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonFTPProbesGroup.setDescription("A collection of objects providing information specific to FTP Probes.")

cslbHealthMonHTTPProbesCommmonGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 5)
)
cslbHealthMonHTTPProbesCommmonGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHttpRequestMethod"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHttpRequestUrl"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHeaderFieldValue"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHeaderRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgVersion"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgPersistence"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgHashValid"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgHashName"))
)
if mibBuilder.loadTexts:
    cslbHealthMonHTTPProbesCommmonGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonHTTPProbesCommmonGroup.setDescription("A collection of objects providing information specific to both HTTP and HTTPS Probes.")

cslbHealthMonHTTPSProbesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 6)
)
cslbHealthMonHTTPSProbesGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgCipherSuite"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgSslTlsVersion"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgSslSessionReuse"))
)
if mibBuilder.loadTexts:
    cslbHealthMonHTTPSProbesGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cslbHealthMonHTTPSProbesGroup.setDescription("A collection of objects providing information specific to HTTPS Probes.")

cslbHealthMonTFTPProbesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 7)
)
cslbHealthMonTFTPProbesGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeTftpRequestMethod"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeTftpRequestFileName"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeTftpRequestFileType"))
)
if mibBuilder.loadTexts:
    cslbHealthMonTFTPProbesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonTFTPProbesGroup.setDescription("A collection of objects providing information specific to TFTP Probes.")

cslbHealthMonIMAPProbesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 8)
)
cslbHealthMonIMAPProbesGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeIMAPMailBox"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeIMAPMethodName"))
)
if mibBuilder.loadTexts:
    cslbHealthMonIMAPProbesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonIMAPProbesGroup.setDescription("A collection of objects providing information specific to IMAP Probes.")

cslbHealthMonProbeScriptGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 9)
)
cslbHealthMonProbeScriptGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeScriptName"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeScriptArguments"))
)
if mibBuilder.loadTexts:
    cslbHealthMonProbeScriptGroup.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonProbeScriptGroup.setDescription("The collection of objects to configure scripted probes in an SLB device.")

cslbHealthMonHTTPSProbesGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 10)
)
cslbHealthMonHTTPSProbesGroupRev1.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgCipherSuite"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgSslTlsVersion"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPCfgSslSessionReuse"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeHTTPSslTlsVersionSupported"))
)
if mibBuilder.loadTexts:
    cslbHealthMonHTTPSProbesGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonHTTPSProbesGroupRev1.setDescription("A collection of objects providing information specific to HTTPS Probes.")

cslbHealthMonServerProbesGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 11)
)
cslbHealthMonServerProbesGroupRev1.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeInterval"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeRetries"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeFailedInterval"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeReceiveTimeout"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeTcpOpenTimeout"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeAlternateDestAddrType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeAlternateDestAddr"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeDnsDomainName"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxDnsProbeIpRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeExpectStatusMaxValue"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeExpectStatusRowStatus"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbePort"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeDescription"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeProtocolType"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeRouteMethod"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbePriority"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbxProbeState"))
)
if mibBuilder.loadTexts:
    cslbHealthMonServerProbesGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cslbHealthMonServerProbesGroupRev1.setDescription("The third revision of the collection of SLB server health probe objects.")

cshMonSfarmrealserverProbeStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 12)
)
cshMonSfarmrealserverProbeStatsGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmRealProbesPassed"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmRealProbesFailed"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmRealProbeHealthMonState"))
)
if mibBuilder.loadTexts:
    cshMonSfarmrealserverProbeStatsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cshMonSfarmrealserverProbeStatsGroup.setDescription("Group of objects providing statistics of a probe applied to a real server.")

cshMonSfarmrealserverProbeStatsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 13)
)
cshMonSfarmrealserverProbeStatsGroupRev1.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealPassedProbes"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealFailedProbes"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealProbeHealthMonState"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealProbeLastProbeTime"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealProbeLastActiveTime"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonServerfarmRealProbeLastFailedTime"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeInheritedPortType"))
)
if mibBuilder.loadTexts:
    cshMonSfarmrealserverProbeStatsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cshMonSfarmrealserverProbeStatsGroupRev1.setDescription("Group of objects providing statistics of a probe applied to a real server.")

cshMonProbeTypeStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 14)
)
cshMonProbeTypeStatsGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalSentProbes"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalPassedProbes"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalConnectionErrors"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalReceivedRSTs"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalReceiveTimeouts"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalSendFailures"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalFailedProbes"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalRefusedConns"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalOpenTimeouts"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTotalActiveSockets"))
)
if mibBuilder.loadTexts:
    cshMonProbeTypeStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshMonProbeTypeStatsGroup.setDescription("Group of objects providing statistics per probe type.")

cshMonNotifObjectsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 15)
)
cshMonNotifObjectsGroup.setObjects(
    ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSocketOverusageCount")
)
if mibBuilder.loadTexts:
    cshMonNotifObjectsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cshMonNotifObjectsGroup.setDescription("Group of notification objects.")


# Notification objects

cshMonSocketOveruse = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 0, 1)
)
cshMonSocketOveruse.setObjects(
    ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSocketOverusageCount")
)
if mibBuilder.loadTexts:
    cshMonSocketOveruse.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cshMonSocketOveruse.setDescription("The notification is generated when probes socket usage exceeds or equals 90% atleast 100 times in one minute. The object cshMonSocketOverusageCount represents the number of times the probes socket usage exceeded 90 percentage in that minute.")

cshMonSocketNormalUse = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 0, 2)
)
cshMonSocketNormalUse.setObjects(
    ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSocketOverusageCount")
)
if mibBuilder.loadTexts:
    cshMonSocketNormalUse.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cshMonSocketNormalUse.setDescription("The notification is generated when the probes socket usage becomes normal i.e the socket usage does not exceed 90% 100 or more times in that minute and after cshMonSocketOveruse notification is generated. The object cshMonSocketOverusageCount represents the number of times the probes socket usage exceeded 90 percentage in that minute.")


# Notifications groups

cshMonNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 2, 16)
)
cshMonNotifGroup.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cshMonSocketOveruse"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSocketNormalUse"))
)
if mibBuilder.loadTexts:
    cshMonNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cshMonNotifGroup.setDescription("A collection of objects providing healthmon notifications.")


# Agent capabilities


# Module compliance

ciscoSlbHealthMonMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 1, 1)
)
ciscoSlbHealthMonMIBCompliance.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonServerProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeCfgExtGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPProbesCommmonGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPSProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonSIPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonTFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonIMAPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeScriptGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SLB Health monitoring MIB.")

ciscoSlbHealthMonMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 1, 2)
)
ciscoSlbHealthMonMIBComplianceRev1.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonServerProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeCfgExtGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPProbesCommmonGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPSProbesGroupRev1"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonSIPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonTFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonIMAPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeScriptGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco SLB Health monitoring MIB.")

ciscoSlbHealthMonMIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 1, 3)
)
ciscoSlbHealthMonMIBComplianceRev2.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonServerProbesGroupRev1"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeCfgExtGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmrealserverProbeStatsGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPProbesCommmonGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPSProbesGroupRev1"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonSIPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonTFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonIMAPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeScriptGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBComplianceRev2.setDescription("The compliance statement for entities which implement the Cisco SLB Health monitoring MIB.")

ciscoSlbHealthMonMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 508, 2, 1, 4)
)
ciscoSlbHealthMonMIBComplianceRev3.setObjects(
      *(("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonServerProbesGroupRev1"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeCfgExtGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonSfarmrealserverProbeStatsGroupRev1"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonProbeTypeStatsGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPProbesCommmonGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonHTTPSProbesGroupRev1"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonSIPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonTFTPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonIMAPProbesGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cslbHealthMonProbeScriptGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonNotifObjectsGroup"),
        ("CISCO-SLB-HEALTH-MON-MIB", "cshMonNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBComplianceRev3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSlbHealthMonMIBComplianceRev3.setDescription("The compliance statement for entities which implement the Cisco SLB Health monitoring MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SLB-HEALTH-MON-MIB",
    **{"SlbProbeType": SlbProbeType,
       "CiscoProbeHealthMonState": CiscoProbeHealthMonState,
       "CiscoProbeInheritedPortType": CiscoProbeInheritedPortType,
       "cslbxProbeCfgTable": cslbxProbeCfgTable,
       "cslbxProbeCfgEntry": cslbxProbeCfgEntry,
       "cslbxProbeName": cslbxProbeName,
       "cslbxProbeType": cslbxProbeType,
       "cslbxProbeInterval": cslbxProbeInterval,
       "cslbxProbeRetries": cslbxProbeRetries,
       "cslbxProbeFailedInterval": cslbxProbeFailedInterval,
       "cslbxProbeReceiveTimeout": cslbxProbeReceiveTimeout,
       "cslbxProbeTcpOpenTimeout": cslbxProbeTcpOpenTimeout,
       "cslbxProbeAlternateDestAddrType": cslbxProbeAlternateDestAddrType,
       "cslbxProbeAlternateDestAddr": cslbxProbeAlternateDestAddr,
       "cslbxProbeDnsDomainName": cslbxProbeDnsDomainName,
       "cslbxProbeHttpRequestMethod": cslbxProbeHttpRequestMethod,
       "cslbxProbeHttpRequestUrl": cslbxProbeHttpRequestUrl,
       "cslbxProbeRowStatus": cslbxProbeRowStatus,
       "cslbxProbeScriptName": cslbxProbeScriptName,
       "cslbxProbeScriptArguments": cslbxProbeScriptArguments,
       "cslbxProbePort": cslbxProbePort,
       "cslbxProbeDescription": cslbxProbeDescription,
       "cslbxProbeRouteMethod": cslbxProbeRouteMethod,
       "cslbxProbeProtocolType": cslbxProbeProtocolType,
       "cslbxProbePassCount": cslbxProbePassCount,
       "cslbxProbePriority": cslbxProbePriority,
       "cslbxProbeUserName": cslbxProbeUserName,
       "cslbxProbePassword": cslbxProbePassword,
       "cslbxProbeConnTermination": cslbxProbeConnTermination,
       "cslbxProbeSocketReuse": cslbxProbeSocketReuse,
       "cslbxProbeSendDataType": cslbxProbeSendDataType,
       "cslbxProbeSendData": cslbxProbeSendData,
       "cslbxProbeState": cslbxProbeState,
       "cslbxDnsProbeIpTable": cslbxDnsProbeIpTable,
       "cslbxDnsProbeIpEntry": cslbxDnsProbeIpEntry,
       "cslbxDnsProbeIpProbeName": cslbxDnsProbeIpProbeName,
       "cslbxDnsProbeIpAddressType": cslbxDnsProbeIpAddressType,
       "cslbxDnsProbeIpAddress": cslbxDnsProbeIpAddress,
       "cslbxDnsProbeIpRowStatus": cslbxDnsProbeIpRowStatus,
       "cslbxProbeHeaderCfgTable": cslbxProbeHeaderCfgTable,
       "cslbxProbeHeaderCfgEntry": cslbxProbeHeaderCfgEntry,
       "cslbxProbeHeaderProbeName": cslbxProbeHeaderProbeName,
       "cslbxProbeHeaderFieldName": cslbxProbeHeaderFieldName,
       "cslbxProbeHeaderFieldValue": cslbxProbeHeaderFieldValue,
       "cslbxProbeHeaderRowStatus": cslbxProbeHeaderRowStatus,
       "cslbxProbeExpectStatusCfgTable": cslbxProbeExpectStatusCfgTable,
       "cslbxProbeExpectStatusCfgEntry": cslbxProbeExpectStatusCfgEntry,
       "cslbxProbeExpectStatusProbeName": cslbxProbeExpectStatusProbeName,
       "cslbxProbeExpectStatusMinValue": cslbxProbeExpectStatusMinValue,
       "cslbxProbeExpectStatusMaxValue": cslbxProbeExpectStatusMaxValue,
       "cslbxProbeExpectStatusRowStatus": cslbxProbeExpectStatusRowStatus,
       "cslbxProbeHTTPCfgTable": cslbxProbeHTTPCfgTable,
       "cslbxProbeHTTPCfgEntry": cslbxProbeHTTPCfgEntry,
       "cslbxProbeHTTPCfgVersion": cslbxProbeHTTPCfgVersion,
       "cslbxProbeHTTPCfgPersistence": cslbxProbeHTTPCfgPersistence,
       "cslbxProbeHTTPCfgHashValid": cslbxProbeHTTPCfgHashValid,
       "cslbxProbeHTTPCfgHashName": cslbxProbeHTTPCfgHashName,
       "cslbxProbeHTTPCfgCipherSuite": cslbxProbeHTTPCfgCipherSuite,
       "cslbxProbeHTTPCfgSslTlsVersion": cslbxProbeHTTPCfgSslTlsVersion,
       "cslbxProbeHTTPCfgSslSessionReuse": cslbxProbeHTTPCfgSslSessionReuse,
       "cslbxProbeHTTPSslTlsVersionSupported": cslbxProbeHTTPSslTlsVersionSupported,
       "cslbxProbeSIPCfgTable": cslbxProbeSIPCfgTable,
       "cslbxProbeSIPCfgEntry": cslbxProbeSIPCfgEntry,
       "cslbxProbeSIPRegAddress": cslbxProbeSIPRegAddress,
       "cslbxProbeFTPCfgTable": cslbxProbeFTPCfgTable,
       "cslbxProbeFTPCfgEntry": cslbxProbeFTPCfgEntry,
       "cslbxProbeFtpRequestMethod": cslbxProbeFtpRequestMethod,
       "cslbxProbeFtpRequestFileName": cslbxProbeFtpRequestFileName,
       "cslbxProbeFtpRequestFileType": cslbxProbeFtpRequestFileType,
       "cslbxProbeTFTPCfgTable": cslbxProbeTFTPCfgTable,
       "cslbxProbeTFTPCfgEntry": cslbxProbeTFTPCfgEntry,
       "cslbxProbeTftpRequestMethod": cslbxProbeTftpRequestMethod,
       "cslbxProbeTftpRequestFileName": cslbxProbeTftpRequestFileName,
       "cslbxProbeTftpRequestFileType": cslbxProbeTftpRequestFileType,
       "cslbxProbeIMAPCfgTable": cslbxProbeIMAPCfgTable,
       "cslbxProbeIMAPCfgEntry": cslbxProbeIMAPCfgEntry,
       "cslbxProbeIMAPMailBox": cslbxProbeIMAPMailBox,
       "cslbxProbeIMAPMethodName": cslbxProbeIMAPMethodName,
       "ciscoSlbHealthMonMIB": ciscoSlbHealthMonMIB,
       "ciscoSlbHealthMonMIBNotifs": ciscoSlbHealthMonMIBNotifs,
       "cshMonSocketOveruse": cshMonSocketOveruse,
       "cshMonSocketNormalUse": cshMonSocketNormalUse,
       "ciscoSlbHealthMonMIBObjects": ciscoSlbHealthMonMIBObjects,
       "cshMonSfarmProbes": cshMonSfarmProbes,
       "cshMonSfarmRealProbeStatsTable": cshMonSfarmRealProbeStatsTable,
       "cshMonSfarmRealProbeStatsEntry": cshMonSfarmRealProbeStatsEntry,
       "cshMonSfarmRealServerName": cshMonSfarmRealServerName,
       "cshMonSfarmRealServerPort": cshMonSfarmRealServerPort,
       "cshMonSfarmRealProbesPassed": cshMonSfarmRealProbesPassed,
       "cshMonSfarmRealProbesFailed": cshMonSfarmRealProbesFailed,
       "cshMonSfarmRealProbeHealthMonState": cshMonSfarmRealProbeHealthMonState,
       "cshMonProbeTypeStatsTable": cshMonProbeTypeStatsTable,
       "cshMonProbeTypeStatsEntry": cshMonProbeTypeStatsEntry,
       "cshMonProbeTotalSentProbes": cshMonProbeTotalSentProbes,
       "cshMonProbeTotalPassedProbes": cshMonProbeTotalPassedProbes,
       "cshMonProbeTotalConnectionErrors": cshMonProbeTotalConnectionErrors,
       "cshMonProbeTotalReceivedRSTs": cshMonProbeTotalReceivedRSTs,
       "cshMonProbeTotalReceiveTimeouts": cshMonProbeTotalReceiveTimeouts,
       "cshMonProbeTotalSendFailures": cshMonProbeTotalSendFailures,
       "cshMonProbeTotalFailedProbes": cshMonProbeTotalFailedProbes,
       "cshMonProbeTotalRefusedConns": cshMonProbeTotalRefusedConns,
       "cshMonProbeTotalOpenTimeouts": cshMonProbeTotalOpenTimeouts,
       "cshMonProbeTotalActiveSockets": cshMonProbeTotalActiveSockets,
       "cshMonServerfarmRealProbeStatsTable": cshMonServerfarmRealProbeStatsTable,
       "cshMonServerfarmRealProbeStatsEntry": cshMonServerfarmRealProbeStatsEntry,
       "cshMonServerfarmRealServerName": cshMonServerfarmRealServerName,
       "cshMonServerfarmRealServerPort": cshMonServerfarmRealServerPort,
       "cshMonProbeInheritedPort": cshMonProbeInheritedPort,
       "cshMonServerfarmRealPassedProbes": cshMonServerfarmRealPassedProbes,
       "cshMonServerfarmRealFailedProbes": cshMonServerfarmRealFailedProbes,
       "cshMonServerfarmRealProbeHealthMonState": cshMonServerfarmRealProbeHealthMonState,
       "cshMonServerfarmRealProbeLastProbeTime": cshMonServerfarmRealProbeLastProbeTime,
       "cshMonServerfarmRealProbeLastActiveTime": cshMonServerfarmRealProbeLastActiveTime,
       "cshMonServerfarmRealProbeLastFailedTime": cshMonServerfarmRealProbeLastFailedTime,
       "cshMonProbeInheritedPortType": cshMonProbeInheritedPortType,
       "ciscoSlbHealthMonNotifObjects": ciscoSlbHealthMonNotifObjects,
       "cshMonSocketOverusageCount": cshMonSocketOverusageCount,
       "ciscoSlbHealthMonMIBConformance": ciscoSlbHealthMonMIBConformance,
       "ciscoSlbHealthMonMIBCompliances": ciscoSlbHealthMonMIBCompliances,
       "ciscoSlbHealthMonMIBCompliance": ciscoSlbHealthMonMIBCompliance,
       "ciscoSlbHealthMonMIBComplianceRev1": ciscoSlbHealthMonMIBComplianceRev1,
       "ciscoSlbHealthMonMIBComplianceRev2": ciscoSlbHealthMonMIBComplianceRev2,
       "ciscoSlbHealthMonMIBComplianceRev3": ciscoSlbHealthMonMIBComplianceRev3,
       "ciscoSlbHealthMonMIBGroups": ciscoSlbHealthMonMIBGroups,
       "cslbHealthMonServerProbesGroup": cslbHealthMonServerProbesGroup,
       "cslbHealthMonProbeCfgExtGroup": cslbHealthMonProbeCfgExtGroup,
       "cslbHealthMonSIPProbesGroup": cslbHealthMonSIPProbesGroup,
       "cslbHealthMonFTPProbesGroup": cslbHealthMonFTPProbesGroup,
       "cslbHealthMonHTTPProbesCommmonGroup": cslbHealthMonHTTPProbesCommmonGroup,
       "cslbHealthMonHTTPSProbesGroup": cslbHealthMonHTTPSProbesGroup,
       "cslbHealthMonTFTPProbesGroup": cslbHealthMonTFTPProbesGroup,
       "cslbHealthMonIMAPProbesGroup": cslbHealthMonIMAPProbesGroup,
       "cslbHealthMonProbeScriptGroup": cslbHealthMonProbeScriptGroup,
       "cslbHealthMonHTTPSProbesGroupRev1": cslbHealthMonHTTPSProbesGroupRev1,
       "cslbHealthMonServerProbesGroupRev1": cslbHealthMonServerProbesGroupRev1,
       "cshMonSfarmrealserverProbeStatsGroup": cshMonSfarmrealserverProbeStatsGroup,
       "cshMonSfarmrealserverProbeStatsGroupRev1": cshMonSfarmrealserverProbeStatsGroupRev1,
       "cshMonProbeTypeStatsGroup": cshMonProbeTypeStatsGroup,
       "cshMonNotifObjectsGroup": cshMonNotifObjectsGroup,
       "cshMonNotifGroup": cshMonNotifGroup}
)
